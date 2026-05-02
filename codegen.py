class CodeGenerator:
    def generate(self, instructions):
        asm = []
        for inst in instructions:
            if inst[0] == 'ASSIGN':
                val, target = inst[1], inst[2]
                asm.append(f"MOV {target}, {val}")
            elif inst[0] == 'PLUS':
                op, left, right, temp = inst
                asm.append(f"MOV {temp}, {left}")
                asm.append(f"ADD {temp}, {right}")
            elif inst[0] == 'MINUS':
                op, left, right, temp = inst
                asm.append(f"MOV {temp}, {left}")
                asm.append(f"SUB {temp}, {right}")
            elif inst[0] == 'MUL':
                op, left, right, temp = inst
                asm.append(f"MOV {temp}, {left}")
                asm.append(f"IMUL {temp}, {right}")
            elif inst[0] == 'DIV':
                op, left, right, temp = inst
                asm.append(f"MOV EAX, {left}")
                asm.append(f"IDIV {right}")
                asm.append(f"MOV {temp}, EAX")
            elif inst[0] == 'LABEL':
                asm.append(f"{inst[1]}:")
            elif inst[0] == 'JUMP':
                asm.append(f"JMP {inst[1]}")
            elif inst[0] == 'IF_FALSE':
                # IF_FALSE t_cond, L_END
                asm.append(f"CMP {inst[1]}, 1")
                asm.append(f"JNE {inst[2]}")
            elif inst[0] in ('EQ', 'LT', 'GT'):
                op, left, right, temp = inst
                asm.append(f"MOV EAX, {left}")
                asm.append(f"CMP EAX, {right}")
                if op == 'EQ': asm.append(f"SETE AL")
                elif op == 'LT': asm.append(f"SETL AL")
                elif op == 'GT': asm.append(f"SETG AL")
                asm.append(f"MOVZX EAX, AL")
                asm.append(f"MOV {temp}, EAX")
        return asm
