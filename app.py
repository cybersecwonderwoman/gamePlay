from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room, leave_room
import time
import uuid
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'gameplay_secret'
socketio = SocketIO(app, cors_allowed_origins="*")

# Armazenamento em memória
games = {}
players = {}

class Game:
    def __init__(self, quiz_data):
        self.id = str(uuid.uuid4())[:6].upper()
        self.quiz = quiz_data
        self.players = {}
        self.current_question = 0
        self.question_start_time = None
        self.status = 'waiting'  # waiting, question, results, finished
        self.timer_duration = quiz_data.get('timer', 30)
        self.shuffle_answers = quiz_data.get('shuffle', False)

@app.route('/')
def index():
    return render_template('host.html')

@app.route('/join/<game_id>')
def join_game(game_id):
    return render_template('player.html', game_id=game_id)

@app.route('/create_game', methods=['POST'])
def create_game():
    quiz_data = request.json
    game = Game(quiz_data)
    games[game.id] = game
    return jsonify({'game_id': game.id})

@socketio.on('join_game')
def handle_join(data):
    game_id = data['game_id']
    player_name = data['player_name']
    
    if game_id not in games:
        emit('error', {'message': 'Jogo não encontrado'})
        return
    
    player_id = str(uuid.uuid4())
    games[game_id].players[player_id] = {
        'name': player_name,
        'score': 0,
        'sid': request.sid
    }
    
    join_room(game_id)
    emit('joined', {'player_id': player_id})
    socketio.emit('player_joined', {'name': player_name}, room=game_id)

@socketio.on('start_game')
def handle_start_game(data):
    game_id = data['game_id']
    game = games[game_id]
    game.status = 'question'
    game.question_start_time = time.time()
    
    question = game.quiz['questions'][0]
    options = question['options'].copy()
    
    if game.shuffle_answers:
        items = list(options.items())
        random.shuffle(items)
        options = dict(items)
    
    socketio.emit('question', {
        'question': question['question'],
        'options': options,
        'number': 1,
        'total': len(game.quiz['questions']),
        'timer': game.timer_duration
    }, room=game_id)

@socketio.on('answer')
def handle_answer(data):
    game_id = data['game_id']
    player_id = data['player_id']
    answer = data['answer']
    
    game = games[game_id]
    question = game.quiz['questions'][game.current_question]
    
    if answer == question['correct']:
        response_time = time.time() - game.question_start_time
        points = max(100 - int(response_time * 10), 10)
        game.players[player_id]['score'] += points
    
    emit('answer_received')

@socketio.on('next_question')
def handle_next_question(data):
    game_id = data['game_id']
    game = games[game_id]
    game.current_question += 1
    
    if game.current_question >= len(game.quiz['questions']):
        # Ranking final
        ranking = sorted(game.players.values(), key=lambda x: x['score'], reverse=True)
        socketio.emit('final_results', {'ranking': ranking}, room=game_id)
        game.status = 'finished'
    else:
        game.question_start_time = time.time()
        question = game.quiz['questions'][game.current_question]
        options = question['options'].copy()
        
        if game.shuffle_answers:
            items = list(options.items())
            random.shuffle(items)
            options = dict(items)
        
        socketio.emit('question', {
            'question': question['question'],
            'options': options,
            'number': game.current_question + 1,
            'total': len(game.quiz['questions']),
            'timer': game.timer_duration
        }, room=game_id)

@socketio.on('show_results')
def handle_show_results(data):
    game_id = data['game_id']
    game = games[game_id]
    question = game.quiz['questions'][game.current_question]
    ranking = sorted(game.players.values(), key=lambda x: x['score'], reverse=True)
    
    socketio.emit('question_results', {
        'correct_answer': question['correct'],
        'ranking': ranking[:5]
    }, room=game_id)

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
