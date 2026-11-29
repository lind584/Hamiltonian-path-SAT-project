# Hamiltonian path SAT project
# Documentation
## Problem description
A graph contains a Hamiltonian path if and only if it has a path which connects all the vertices. Therefore, we need to tell if a graph has a Hamiltonian path or not. We have an input graph: This includes the information about which edges of the graph are present in such graph based on which vertices connect them. The graph is going to be directed.
We need to encode it in a CNF formula. Every vertex needs to be visited exactly once in order for a H. path to exist. It is known that this problem is NP-complete.

The SAT solver used is [Glucose](https://www.labri.fr/perso/lsimon/research/glucose/), more specifically [Glucose 4.2.1](https://github.com/audemard/glucose/releases/tag/4.2.1).


### Input
N = number of vertices of the graph on the first line
For each line after that, an edge oriented from ith to jth vertex.
An example of a valid input:
```
4
1 2
2 3
3 4
```
This graph contains a Hamiltonian path. The correct output is:
```
True
```
In case of an unsolvable input, the final output line will be:
```
False
```
## Encoding
The problem is encoded with variables which represent a vertex at a specific position. We have n vertices v, each can be present at a specific position p. Each variable vertex(v,p) represents a vertex v at position p.
What we need to encode:
 - Each vertex appears at least once

    $\bigvee_{p=0}^{n-1} vertex(v,p)$ for each $v$

 - Each vertex appears at most once

    $\bigwedge_{0 \le p_1 < p_2 < n} \neg vertex(v,p_1) \vee \neg vertex(v,p_2)$ for each $v$

 - Each position has at least one vertex

    $\bigvee_{v=0}^{n-1} vertex(v,p)$ for each $p$

 - Each position has at most one vertex

    $\bigwedge_{0 \le u < w < n} \neg vertex(u,p) \vee \neg vertex(w,p)$ for each $p$

 - No directed edges are missing

    $\bigwedge_{(u,v) \notin E, u \neq v} \neg vertex(u,p) \vee \neg vertex(v,p+1)$ for each $p < n-1$

## User documentation
Basic usage:
```
hamiltonian-path.py [-i INPUT] [-o OUTPUT] [-s SOLVER] [-v {0,1}]
```
* `-i INPUT`, `--input INPUT` : The instance file. Default: "input.in".
* `-o OUTPUT`, `--output OUTPUT` : Output file for the DIMACS format (i.e. the CNF formula).
* `-s SOLVER`, `--solver SOLVER` : The SAT solver to be used.
*  `-v {0,1}`, `--verb {0,1}` :  Verbosity of the SAT solver used.

## Example instances
* `input_sat1.in`: A 4-vertex solvable instance.
* `input_unsat1.in`: A simple 4-vertex unsolvable instance.
* `input_unsat2.in`: An unsolvable instance of 4 vertices where all are theoretically connected, yet a *Hamiltonian* path does not exist here.
* `input_sat_medium.in`: A medium, solvable instance of 5 vertices.
* `input_sat_hard.in`: A solvable instance of 15 vertices. [Source](https://houseofgraphs.org/graphs/16695)
* `input_sat_haaaard.in`: A solvable instance of 105 vertices, runs in approximately 1103.72 s (18.3 min!) on our machine. [Source](https://houseofgraphs.org/graphs/1347)

## Experiments
Experiments were run on 8 × Intel® Core™ i5-10300H CPU @ 2.50GHz on 16 GiB of RAM (15,5 GiB usable) on Debian 13 Linux.

| *instance* | *num of vertices* | *solvable?* |  *time*  |
|-----------:|:-----------------:|:-----------:|:--------:|
| `input_sat1.in` | 4 | SAT | 0.0119419 s |
| `input_unsat1.in` | 4 | UNSAT | 0.011385 s |
| `input_unsat2.in` | 4 | UNSAT | 0.00345182 s *(fastest)* |
| `input_sat_medium.in` | 5 | SAT | 0.0122581 s |
| `input_sat_hard.in` | 15 | SAT | 0.0208421 s |
| `input_sat_haaaard.in` | 105 | SAT | 1103.72 s *(slowest)* |

What is interesting is that the `input_sat_hard.in` problem kept giving us different time in seconds. At first, it took 0.0208421 s, but the highest measured time on the very same machine is 0.110096 s.
`input_unsat2.in` ruled out the possibility of a Hamiltonian path very quickly because of unit propagation.
Every single instance, except for the very hard and slowest example of the 105-vertex graph `input_sat_haaaard.in`, gave us a very fast calculation. The aforementioned slowest instance took 18 minutes to finish successfully.