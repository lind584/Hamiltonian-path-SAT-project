import subprocess
from argparse import ArgumentParser

def load_instance(input_file_name):
    # read the input instance
    edges = [] #more precisely, this will be a list where the first item is the number of vertices and the next items are the edges with start and end vertex
    with open(input_file_name, "r") as file:
        for line in file:
            line = line.split()
            if line:
                line = [int(i) for i in line]
                edges.append(line)
    return edges

def encode(instance, n):
    # given the instance, create a cnf formula, i.e. a list of lists of integers

    cnf = []
    
    # each vertex appears at least and at most once
    for v in range(n):
        clause = []
        for p in range(n):
            clause.append(varID(v,p,n)) #v at p1 OR at p2 OR ...
        cnf.append(clause)
        for p1 in range(n):
            for p2 in range(p1+1, n):
                cnf.append([-varID(v,p1,n), -varID(v,p2,n)]) #not v on position p1 OR not v on position p2 for each two pos
    # each position has at least and at most one vertex there
    for p in range(n):
        clause = []
        for v in range(n):
            clause.append(varID(v,p,n)) #v1 OR v2 OR ...
        cnf.append(clause)
        for u in range(n):
            for w in range(u+1, n):
                cnf.append([-varID(u,p,n), -varID(w,p,n)]) #not u OR not w for each two
    # ensure no directed edges are missing (at least 1->2, not necessarily 2->1)
    for u in range(n):
        for v in range(n):
            if [u+1,v+1] not in edges and u != v: #+1 since the input is indexed from 1, not from 0
                for p in range(n-1):
                    cnf.append([-varID(u,p,n), -varID(v,p+1,n)])
    return cnf

def varID(v, p, n):
    return v*n + p + 1

def call_solver(cnf, nr_vars, output_name, solver_name, verbosity):
    # print CNF into formula.cnf in DIMACS format
    with open(output_name, "w") as file:
        file.write("p cnf " + str(nr_vars) + " " + str(len(cnf)) + '\n')
        for clause in cnf:
            file.write(' '.join(str(lit) for lit in clause) + ' 0\n')

    # call the solver and return the output
    return subprocess.run(['./' + solver_name, '-model', '-verb=' + str(verbosity) , output_name], stdout=subprocess.PIPE)

def print_result(result):
    for line in result.stdout.decode('utf-8').split('\n'):
        print(line)                 # print the whole output of the SAT solver to stdout, so you can see the raw output for yourself

    # check the returned result
    if (result.returncode == 20):       # returncode for SAT is 10, for UNSAT is 20
        print(False)
        return

    # parse the model from the output of the solver
    # the model starts with 'v'
    model = []
    for line in result.stdout.decode('utf-8').split('\n'):
        if line.startswith("v"):    # there might be more lines of the model, each starting with 'v'
            vars = line.split(" ")
            vars.remove("v")
            model.extend(int(v) for v in vars)      
    model.remove(0) # 0 is the end of the model, just ignore it

    # decode the meaning of the assignment
    path = []
    for p in range(n):
        for vertex in range(n):
            if model[varID(vertex,p,n) - 1] in vars:
                path.append(vertex)
    print(True)
    print()


if __name__ == "__main__":

    parser = ArgumentParser()

    parser.add_argument(
        "-i",
        "--input",
        default="instances/input_sat_medium.in",
        type=str,
        help=(
            "The instance file."
        ),
    )
    parser.add_argument(
        "-o",
        "--output",
        default="formula.cnf",
        type=str,
        help=(
            "Output file for the DIMACS format (i.e. the CNF formula)."
        ),
    )
    parser.add_argument(
        "-s",
        "--solver",
        default="glucose-syrup",
        type=str,
        help=(
            "The SAT solver to be used."
        ),
    )
    parser.add_argument(
        "-v",
        "--verb",
        default=1,
        type=int,
        choices=range(0,2),
        help=(
            "Verbosity of the SAT solver used."
        ),
    )
    args = parser.parse_args()

    # get the input instance
    instance = load_instance(args.input)
    n = instance[0][0]
    edges = instance[1:]

    # encode the problem to create CNF formula
    cnf = encode(instance, n)
    nr_vars = n*n

    # call the SAT solver and get the result
    result = call_solver(cnf, nr_vars, args.output, args.solver, args.verb)

    # interpret the result and print it in a human-readable format
    print_result(result)