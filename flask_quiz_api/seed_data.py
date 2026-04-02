from app import app
from models import Question, Quiz, db


def add_quiz_with_questions(quiz_data, questions):
    existing = Quiz.query.filter_by(title=quiz_data['title']).first()
    if existing:
        print(f"Quiz already exists: {quiz_data['title']}")
        return

    quiz = Quiz(**quiz_data)
    db.session.add(quiz)
    db.session.flush()

    for index, item in enumerate(questions, start=1):
        question = Question(
            quiz_id=quiz.id,
            question_text=item['question_text'],
            option_a=item['option_a'],
            option_b=item['option_b'],
            option_c=item['option_c'],
            option_d=item['option_d'],
            correct_option=item['correct_option'],
            explanation=item['explanation'],
            order=index,
        )
        db.session.add(question)

    db.session.commit()
    print(f"Added quiz: {quiz.title} with {len(questions)} questions")


def seed_data():
    python_quiz = {
        'title': 'Python Basics',
        'description': 'Test your Python fundamentals including variables, loops, lists, and functions.',
        'category': 'Programming',
        'difficulty': 'easy',
        'time_limit_seconds': 300,
        'pass_mark_percent': 50,
        'is_active': True,
    }

    python_questions = [
        {
            'question_text': 'Which symbol is used for comments in Python?',
            'option_a': '//',
            'option_b': '#',
            'option_c': '/* */',
            'option_d': '--',
            'correct_option': 'b',
            'explanation': 'Python uses # for single-line comments.',
        },
        {
            'question_text': 'Which data type is used to store whole numbers?',
            'option_a': 'float',
            'option_b': 'str',
            'option_c': 'int',
            'option_d': 'bool',
            'correct_option': 'c',
            'explanation': 'The int type stores integer values like 5, 10, and -3.',
        },
        {
            'question_text': 'What is the output of len([1, 2, 3, 4])?',
            'option_a': '3',
            'option_b': '4',
            'option_c': '5',
            'option_d': 'Error',
            'correct_option': 'b',
            'explanation': 'The len() function returns the number of items in a list.',
        },
        {
            'question_text': 'Which keyword is used to define a function?',
            'option_a': 'func',
            'option_b': 'define',
            'option_c': 'def',
            'option_d': 'function',
            'correct_option': 'c',
            'explanation': 'Functions in Python start with the def keyword.',
        },
        {
            'question_text': 'Which loop is best when number of iterations is known?',
            'option_a': 'while loop',
            'option_b': 'for loop',
            'option_c': 'do-while loop',
            'option_d': 'if loop',
            'correct_option': 'b',
            'explanation': 'A for loop is typically used when iterating over a sequence or range.',
        },
        {
            'question_text': 'What is the correct way to create a list?',
            'option_a': 'list = (1, 2, 3)',
            'option_b': 'list = [1, 2, 3]',
            'option_c': 'list = {1, 2, 3}',
            'option_d': 'list = <1, 2, 3>',
            'correct_option': 'b',
            'explanation': 'Lists are created using square brackets [].',
        },
        {
            'question_text': 'Which operator checks equality?',
            'option_a': '=',
            'option_b': '!=',
            'option_c': '==',
            'option_d': 'is',
            'correct_option': 'c',
            'explanation': '== compares two values for equality, while = assigns.',
        },
        {
            'question_text': 'What does input() return by default?',
            'option_a': 'int',
            'option_b': 'float',
            'option_c': 'bool',
            'option_d': 'str',
            'correct_option': 'd',
            'explanation': 'input() always returns user input as a string unless converted.',
        },
        {
            'question_text': 'Which method adds an item to the end of a list?',
            'option_a': 'insert()',
            'option_b': 'append()',
            'option_c': 'add()',
            'option_d': 'push()',
            'correct_option': 'b',
            'explanation': 'append() places a new item at the end of a list.',
        },
        {
            'question_text': 'Which keyword is used inside a loop to skip one iteration?',
            'option_a': 'stop',
            'option_b': 'continue',
            'option_c': 'skip',
            'option_d': 'break',
            'correct_option': 'b',
            'explanation': 'continue skips the current iteration and moves to the next.',
        },
    ]

    web_quiz = {
        'title': 'Web Development Fundamentals',
        'description': 'Check your basics of HTML, CSS, and JavaScript.',
        'category': 'Web',
        'difficulty': 'medium',
        'time_limit_seconds': 420,
        'pass_mark_percent': 60,
        'is_active': True,
    }

    web_questions = [
        {
            'question_text': 'Which HTML tag is used for the largest heading?',
            'option_a': '<h6>',
            'option_b': '<head>',
            'option_c': '<h1>',
            'option_d': '<title>',
            'correct_option': 'c',
            'explanation': 'The <h1> tag represents the highest-level heading.',
        },
        {
            'question_text': 'Which CSS property changes text color?',
            'option_a': 'font-color',
            'option_b': 'color',
            'option_c': 'text-style',
            'option_d': 'background-color',
            'correct_option': 'b',
            'explanation': 'The color property controls the text color.',
        },
        {
            'question_text': 'Which JavaScript keyword declares a block-scoped variable?',
            'option_a': 'var',
            'option_b': 'const',
            'option_c': 'let',
            'option_d': 'both let and const',
            'correct_option': 'd',
            'explanation': 'Both let and const are block-scoped, while var is function-scoped.',
        },
        {
            'question_text': 'What does CSS stand for?',
            'option_a': 'Creative Style Sheets',
            'option_b': 'Cascading Style Sheets',
            'option_c': 'Computer Style System',
            'option_d': 'Colorful Style Sheets',
            'correct_option': 'b',
            'explanation': 'CSS stands for Cascading Style Sheets.',
        },
        {
            'question_text': 'Which HTML attribute is used for image alternate text?',
            'option_a': 'src',
            'option_b': 'title',
            'option_c': 'alt',
            'option_d': 'href',
            'correct_option': 'c',
            'explanation': 'The alt attribute provides descriptive text for images.',
        },
        {
            'question_text': 'Which symbol is used to select a class in CSS?',
            'option_a': '#',
            'option_b': '.',
            'option_c': '*',
            'option_d': '&',
            'correct_option': 'b',
            'explanation': 'A dot (.) is used to target class selectors in CSS.',
        },
        {
            'question_text': 'Which method converts JSON text to a JavaScript object?',
            'option_a': 'JSON.parse()',
            'option_b': 'JSON.stringify()',
            'option_c': 'JSON.object()',
            'option_d': 'JSON.convert()',
            'correct_option': 'a',
            'explanation': 'JSON.parse() reads a JSON string and returns an object.',
        },
        {
            'question_text': 'Which HTML element is used to create a hyperlink?',
            'option_a': '<link>',
            'option_b': '<a>',
            'option_c': '<href>',
            'option_d': '<url>',
            'correct_option': 'b',
            'explanation': 'The <a> element with href is used for links.',
        },
        {
            'question_text': 'Which CSS layout uses rows and columns in two dimensions?',
            'option_a': 'Flexbox',
            'option_b': 'Grid',
            'option_c': 'Inline',
            'option_d': 'Float',
            'correct_option': 'b',
            'explanation': 'CSS Grid is a two-dimensional layout system.',
        },
        {
            'question_text': 'What is the default HTTP method for HTML forms if not specified?',
            'option_a': 'POST',
            'option_b': 'PUT',
            'option_c': 'PATCH',
            'option_d': 'GET',
            'correct_option': 'd',
            'explanation': 'Forms use GET by default unless method="post" is set.',
        },
    ]

    general_quiz = {
        'title': 'General Knowledge',
        'description': 'A mix of easy general awareness questions.',
        'category': 'General',
        'difficulty': 'easy',
        'time_limit_seconds': 300,
        'pass_mark_percent': 40,
        'is_active': True,
    }

    general_questions = [
        {
            'question_text': 'Which planet is known as the Red Planet?',
            'option_a': 'Earth',
            'option_b': 'Mars',
            'option_c': 'Jupiter',
            'option_d': 'Venus',
            'correct_option': 'b',
            'explanation': 'Mars looks red due to iron oxide on its surface.',
        },
        {
            'question_text': 'How many continents are there on Earth?',
            'option_a': '5',
            'option_b': '6',
            'option_c': '7',
            'option_d': '8',
            'correct_option': 'c',
            'explanation': 'There are seven continents: Asia, Africa, North America, South America, Antarctica, Europe, and Australia.',
        },
        {
            'question_text': 'What is the capital city of Japan?',
            'option_a': 'Seoul',
            'option_b': 'Bangkok',
            'option_c': 'Kyoto',
            'option_d': 'Tokyo',
            'correct_option': 'd',
            'explanation': 'Tokyo is the capital of Japan.',
        },
        {
            'question_text': 'Which gas do plants absorb from the atmosphere?',
            'option_a': 'Oxygen',
            'option_b': 'Carbon Dioxide',
            'option_c': 'Nitrogen',
            'option_d': 'Hydrogen',
            'correct_option': 'b',
            'explanation': 'Plants absorb carbon dioxide for photosynthesis.',
        },
        {
            'question_text': 'Who wrote the play Romeo and Juliet?',
            'option_a': 'Charles Dickens',
            'option_b': 'William Shakespeare',
            'option_c': 'Jane Austen',
            'option_d': 'Mark Twain',
            'correct_option': 'b',
            'explanation': 'Romeo and Juliet is one of Shakespeare\'s most famous plays.',
        },
        {
            'question_text': 'What is the largest ocean on Earth?',
            'option_a': 'Indian Ocean',
            'option_b': 'Atlantic Ocean',
            'option_c': 'Pacific Ocean',
            'option_d': 'Arctic Ocean',
            'correct_option': 'c',
            'explanation': 'The Pacific Ocean is the largest and deepest ocean.',
        },
        {
            'question_text': 'Which country is known as the Land of the Rising Sun?',
            'option_a': 'China',
            'option_b': 'Japan',
            'option_c': 'Thailand',
            'option_d': 'India',
            'correct_option': 'b',
            'explanation': 'Japan is commonly called the Land of the Rising Sun.',
        },
        {
            'question_text': 'How many days are there in a leap year?',
            'option_a': '365',
            'option_b': '366',
            'option_c': '364',
            'option_d': '367',
            'correct_option': 'b',
            'explanation': 'A leap year includes one extra day in February, totaling 366 days.',
        },
        {
            'question_text': 'Which instrument has black and white keys?',
            'option_a': 'Guitar',
            'option_b': 'Flute',
            'option_c': 'Violin',
            'option_d': 'Piano',
            'correct_option': 'd',
            'explanation': 'A piano has a keyboard of black and white keys.',
        },
        {
            'question_text': 'What is the boiling point of water at sea level?',
            'option_a': '50 degree C',
            'option_b': '75 degree C',
            'option_c': '100 degree C',
            'option_d': '150 degree C',
            'correct_option': 'c',
            'explanation': 'At normal atmospheric pressure, water boils at 100 degree C.',
        },
    ]

    add_quiz_with_questions(python_quiz, python_questions)
    add_quiz_with_questions(web_quiz, web_questions)
    add_quiz_with_questions(general_quiz, general_questions)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_data()
        total_quizzes = Quiz.query.count()
        total_questions = Question.query.count()
        print(f"Seeding complete. Total quizzes: {total_quizzes}, Total questions: {total_questions}")
