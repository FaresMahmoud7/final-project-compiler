class Optimizer:
    def optimize(self, instructions):
        optimized = []
        constants = {}
        
        for inst in instructions:
            if inst[0] == 'ASSIGN':
                val, target = inst[1], inst[2]
                if val.isdigit(): constants[target] = val
                elif val in constants: val = constants[val]
                optimized.append(('ASSIGN', val, target))
            elif inst[0] in ('PLUS', 'MINUS', 'MUL', 'DIV'):
                op, left, right, temp = inst
                left_val = constants.get(left, left)
                right_val = constants.get(right, right)
                if str(left_val).isdigit() and str(right_val).isdigit():
                    l, r = int(left_val), int(right_val)
                    res = 0
                    if op == 'PLUS': res = l + r
                    elif op == 'MINUS': res = l - r
                    elif op == 'MUL': res = l * r
                    elif op == 'DIV': res = l / r
                    constants[temp] = str(res)
                    optimized.append(('ASSIGN', str(res), temp))
                else:
                    optimized.append((op, left_val, right_val, temp))
            elif inst[0] in ('EQ', 'LT', 'GT'):
                # Pass conditions normally for simplicity
                op, left, right, temp = inst
                left_val = constants.get(left, left)
                right_val = constants.get(right, right)
                optimized.append((op, left_val, right_val, temp))
            else:
                # LABEL, JUMP, IF_FALSE
                optimized.append(inst)
                
        return optimized
