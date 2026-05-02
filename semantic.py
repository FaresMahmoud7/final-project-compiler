from parser import Program, Assign, Var, BinOp, Num, IfNode, WhileNode, BlockNode, ConditionNode

class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = {}

    def visit(self, node):
        if isinstance(node, Program):
            for stmt in node.statements: self.visit(stmt)
        elif isinstance(node, BlockNode):
            for stmt in node.statements: self.visit(stmt)
        elif isinstance(node, IfNode):
            self.visit(node.condition)
            self.visit(node.body)
        elif isinstance(node, WhileNode):
            self.visit(node.condition)
            self.visit(node.body)
        elif isinstance(node, ConditionNode):
            self.visit(node.left)
            self.visit(node.right)
        elif isinstance(node, Assign):
            self.visit(node.right)
            self.symbol_table[node.left.value] = True
        elif isinstance(node, BinOp):
            self.visit(node.left)
            self.visit(node.right)
        elif isinstance(node, Var):
            if node.value not in self.symbol_table:
                raise Exception(f"Semantic Error: Variable '{node.value}' is used before being declared!")
        elif isinstance(node, Num):
            pass

    def analyze(self, tree):
        self.symbol_table.clear()
        self.visit(tree)
