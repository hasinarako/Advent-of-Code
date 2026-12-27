def load(number, exemple = False):
    path = f"input/{number}.txt" if not exemple else f"input/{number}_exemple.txt"
    with open(path, "r") as f:
        data = [i.strip() for i in f.readlines()]
    return data

def run(program):
    data = load(2)[0]
    print(f'puzzle : {data}')
    print(solve(data, program))

def solve(puzzle, program):
    count = 0
    indice = 0

    #Aller au premier r
    for i in range(len(puzzle)):
        if puzzle[i]=="r":
            indice = i
            break
    #Lecture des waypoints et incrémentation
    print(program)
    for i in range(len(program)):
        waypoint = program[i]
        try:
            add, indice = search(waypoint, puzzle, indice)
            count += add
        except TypeError:
            print(f"Failed to find '{waypoint}' starting from index {indice}")
            break

    return count

def search(w, data, i):
    step = 0
    for v in range(i, len(data)):
        if data[v]==w and v != i:
            return step, v
        step += 1



def main():
    program = load(2)[0]
    print(f'programme : {program}')
    run(program)


if __name__ == "__main__":
    main()