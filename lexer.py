class TokenType:
    INTEGER, PLUS, MINUS, MUL, DIV = 'INTEGER', 'PLUS', 'MINUS', 'MUL', 'DIV'
    LPAREN, RPAREN, LBRACE, RBRACE = 'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE'
    ID, ASSIGN, SEMI = 'ID', 'ASSIGN', 'SEMI'
    IF, WHILE = 'IF', 'WHILE'
    EQ, LT, GT = 'EQ', 'LT', 'GT'
    EOF = 'EOF'

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    def __repr__(self): return f"Token({self.type}, {repr(self.value)})"

KEYWORDS = {'if': TokenType.IF, 'while': TokenType.WHILE}

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def peek(self):
        peek_pos = self.pos + 1
        if peek_pos > len(self.text) - 1: return None
        return self.text[peek_pos]

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace(): self.advance()

    def get_next_token(self):
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
            if self.current_char.isalpha():
                id_str = ''
                while self.current_char is not None and self.current_char.isalnum():
                    id_str += self.current_char
                    self.advance()
                return Token(KEYWORDS.get(id_str, TokenType.ID), id_str)
            if self.current_char.isdigit():
                num_str = ''
                while self.current_char is not None and self.current_char.isdigit():
                    num_str += self.current_char
                    self.advance()
                return Token(TokenType.INTEGER, num_str)
            if self.current_char == '=':
                if self.peek() == '=':
                    self.advance(); self.advance()
                    return Token(TokenType.EQ, '==')
                self.advance()
                return Token(TokenType.ASSIGN, '=')
            if self.current_char == '<':
                self.advance()
                return Token(TokenType.LT, '<')
            if self.current_char == '>':
                self.advance()
                return Token(TokenType.GT, '>')
            if self.current_char == '{':
                self.advance()
                return Token(TokenType.LBRACE, '{')
            if self.current_char == '}':
                self.advance()
                return Token(TokenType.RBRACE, '}')
            if self.current_char == ';':
                self.advance()
                return Token(TokenType.SEMI, ';')
            if self.current_char == '+':
                self.advance()
                return Token(TokenType.PLUS, '+')
            if self.current_char == '-':
                self.advance()
                return Token(TokenType.MINUS, '-')
            if self.current_char == '*':
                self.advance()
                return Token(TokenType.MUL, '*')
            if self.current_char == '/':
                self.advance()
                return Token(TokenType.DIV, '/')
            if self.current_char == '(':
                self.advance()
                return Token(TokenType.LPAREN, '(')
            if self.current_char == ')':
                self.advance()
                return Token(TokenType.RPAREN, ')')
            raise Exception(f'Lexical Error: Invalid character {self.current_char}')
        return Token(TokenType.EOF, None)
