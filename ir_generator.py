from parser import Program, Assign, Var, BinOp, Num, IfNode, WhileNode, BlockNode, ConditionNode

class IRGenerator:
    def __init__(self):
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def new_label(self):
        self.label_count += 1
        return f"L{self.label_count}"

    def visit(self, node):
        if isinstance(node, Program):
            for stmt in node.statements: self.visit(stmt)
        elif isinstance(node, BlockNode):
            for stmt in node.statements: self.visit(stmt)
        elif isinstance(node, ConditionNode):
            l = self.visit(node.left)
            r = self.visit(node.right)
            t = self.new_temp()
            self.instructions.append((node.op.type, l, r, t))
            return t
        elif isinstance(node, IfNode):
            cond_temp = self.visit(node.condition)
            end_label = self.new_label()
            self.instructions.append(('IF_FALSE', cond_temp, end_label))
            self.visit(node.body)
            self.instructions.append(('LABEL', end_label))
        elif isinstance(node, WhileNode):
            start_label = self.new_label()
            end_label = self.new_label()
            self.instructions.append(('LABEL', start_label))
            cond_temp = self.visit(node.condition)
            self.instructions.append(('IF_FALSE', cond_temp, end_label))
            self.visit(node.body)
            self.instructions.append(('JUMP', start_label))
            self.instructions.append(('LABEL', end_label))
        elif isinstance(node, Assign):
            right_val = self.visit(node.right)
            self.instructions.append(('ASSIGN', right_val, node.left.value))
        elif isinstance(node, BinOp):
            left_val = self.visit(node.left)
            right_val = self.visit(node.right)
            temp = self.new_temp()
            self.instructions.append((node.op.type, left_val, right_val, temp))
            return temp
        elif isinstance(node, Var):
            return node.value
        elif isinstance(node, Num):
            return str(node.value)

    def generate(self, tree):
        self.instructions = []
        self.visit(tree)
        return self.instructions
