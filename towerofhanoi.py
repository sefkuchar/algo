def towerofhanoi(n, from_, to , help):
    if n == 0:
        return
    towerofhanoi(n-1, from_, help, to)
    print(f'Move {n} from:{from_} to {to}')
    towerofhanoi(n-1, help, to, from_)

n = 3

towerofhanoi(n, 'A', 'C', 'B')