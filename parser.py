from lexer import TokenType

class AST: pass
class Program(AST):
    def __init__(self, statements): self.statements = statements
class BlockNode(AST):
    def __init__(self, statements): self.statements = statements
class Assign(AST):
    def __init__(self, left, right): self.left = left; self.right = right
class Var(AST):
    def __init__(self, token): self.token = token; self.value = token.value
class BinOp(AST):
    def __init__(self, left, op, right): self.left = left; self.op = op; self.right = right
class Num(AST):
    def __init__(self, token): self.token = token; self.value = int(token.value)
class ConditionNode(AST):
    def __init__(self, left, op, right): self.left = left; self.op = op; self.right = right
class IfNode(AST):
    def __init__(self, condition, body): self.condition = condition; self.body = body
class WhileNode(AST):
    def __init__(self, condition, body): self.condition = condition; self.body = body

class Parser:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            raise Exception(f'Syntax Error: Expected {token_type}, got {self.current_token.type}')

    def factor(self):
        token = self.current_token
        if token.type == TokenType.INTEGER:
            self.eat(TokenType.INTEGER)
            return Num(token)
        elif token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            node = self.expr()
            self.eat(TokenType.RPAREN)
            return node
        elif token.type == TokenType.ID:
            self.eat(TokenType.ID)
            return Var(token)
        raise Exception("Syntax Error in factor")

    def term(self):
        node = self.factor()
        while self.current_token.type in (TokenType.MUL, TokenType.DIV):
            token = self.current_token
            self.eat(token.type)
            node = BinOp(left=node, op=token, right=self.factor())
        return node

    def expr(self):
        node = self.term()
        while self.current_token.type in (TokenType.PLUS, TokenType.MINUS):
            token = self.current_token
            self.eat(token.type)
            node = BinOp(left=node, op=token, right=self.term())
        return node

    def condition(self):
        left = self.expr()
        token = self.current_token
        if token.type in (TokenType.EQ, TokenType.LT, TokenType.GT):
            self.eat(token.type)
            right = self.expr()
            return ConditionNode(left, token, right)
        raise Exception("Syntax Error: Expected condition operator")

    def assignment_statement(self):
        left = Var(self.current_token)
        self.eat(TokenType.ID)
        self.eat(TokenType.ASSIGN)
        right = self.expr()
        self.eat(TokenType.SEMI)
        return Assign(left, right)

    def if_statement(self):
        self.eat(TokenType.IF)
        self.eat(TokenType.LPAREN)
        cond = self.condition()
        self.eat(TokenType.RPAREN)
        body = self.block()
        return IfNode(cond, body)

    def while_statement(self):
        self.eat(TokenType.WHILE)
        self.eat(TokenType.LPAREN)
        cond = self.condition()
        self.eat(TokenType.RPAREN)
        body = self.block()
        return WhileNode(cond, body)

    def block(self):
        self.eat(TokenType.LBRACE)
        statements = []
        while self.current_token.type != TokenType.RBRACE:
            statements.append(self.statement())
        self.eat(TokenType.RBRACE)
        return BlockNode(statements)

    def statement(self):
        if self.current_token.type == TokenType.IF:
            return self.if_statement()
        elif self.current_token.type == TokenType.WHILE:
            return self.while_statement()
        elif self.current_token.type == TokenType.LBRACE:
            return self.block()
        else:
            return self.assignment_statement()

    def parse(self):
        statements = []
        while self.current_token.type != TokenType.EOF:
            statements.append(self.statement())
        return Program(statements)
