
# SDU-IMADA Entry to the IHTC 2024

The code in this repository implements the solver submitted to
[IHTC-2024](https://ihtc2024.github.io/ "IHTC-2024") competition by the team
SDU-IMADA.

The members of the team are:
- [Ahmad Mahir Othman](https://github.com/Arthod "Ahmad Mahir Othman")
- [Marco Chiarandini](https://github.com/belzebuu "Marco Chiarandini")

At the time of the competition, both members were affiliated to the Department of
Mathematics and Computer Science (IMADA) of the University of Southern Denmark
(SDU).

Out of 32 submissions in total to the competition, the submission by SDU-IMADA
ranked 1st in the open-source only track and 2nd overall.

## Brief Description

The C++ code is the submitted implementation of a heuristic algorithm for the
integrated healthcare timetabling problem, which was the object of the IHTC-2024
competition. The algorithm is based on a multi-neighborhood local search guided
first by simulated annealing and in the last phase of search by iterated local
search.  The algorithm is designed to be efficient and scalable, allowing it to
handle all different problem instances of the competition within the time limit
of 10 minutes on a common 2024 desktop machine utilizing a maximum of 4 threads.

The following documents provide more detailed descriptions of the algorithms and
its performance: 

- The short report submitted contextually to the code [pdf](./doc/report.pdf
  "pdf"), together with a [`.csv` file](./solutions/score.csv) reporting the
  best results on the public instances and the [certificates](./solutions/) of
  these solutions.

- The presentation given at the [EURO 2025 conference](https://euro2025leeds.uk/
  "EURO 2025") in Leeds.
  [Abstract](https://www.euro-online.org/conf/euro34/treat_abstract?frompage=search&paperid=2774
  "EURO 2025") and slides [pdf](./doc/euro2025-slides.pdf "pdf").

- The peer-reviewed journal article describing the algorithm:

  > Ahmad Mahir Othman and Marco Chiarandini.
  > *A multi-neighborhood, lexicographic local search algorithm for the Integrated Healthcare Timetabling Competition 2024*.
  > **Operations Research, Data Analytics and Logistics**, 47:200513, 2026.
  > [https://doi.org/10.1016/j.ordal.2026.200513](https://doi.org/10.1016/j.ordal.2026.200513)

  The published article is available on ScienceDirect:
  [https://www.sciencedirect.com/science/article/pii/S3050784726000152](https://www.sciencedirect.com/science/article/pii/S3050784726000152)


## Building and Running the Code

The code is written in C++ 20 and is tested on Linux systems. It can be
compiled using the included Makefile:
```
make
```
The Makefile is set up to compile the code with the GNU C++ compiler (g++) and
assumes that the source files are located in the `src/` directory. The object
files will be placed in the `build/obj/` directory, and the executable will be placed
in the `build/` directory.

The executable can be run as follows with optional arguments:
```
./build/main [input=../data/ihtc2024_competition_dataset/i01.json] [seed=rnd] [output=out/sol_{...}.json] [debug_level=0]
```
where
- `input` is the input file with i01.json as default. 
- `seed` is the seed with random as default.
- `output` is the location to write the output file.
- `debug_level` is the verbose level. See `config.h` for more info.

For any questions, please do not hesitate to contact the authors via GitHub or
open an issue in this repository.

## Cite
If this software or its results contribute to your research, please cite as below:
```
@article{OTHMAN2026200513,
	title = {A multi-neighborhood, lexicographic local search algorithm for the Integrated Healthcare Timetabling Competition 2024},
	journal = {Operations Research, Data Analytics and Logistics},
	volume = {47},
	pages = {200513},
	year = {2026},
	issn = {3050-7847},
	doi = {https://doi.org/10.1016/j.ordal.2026.200513},
	url = {https://www.sciencedirect.com/science/article/pii/S3050784726000152},
	author = {Ahmad Mahir Othman and Marco Chiarandini},
	keywords = {Combinatorial optimization, Metaheuristics, Local search, Integrated Healthcare Timetabling},
	abstract = {Our entry to the Integrated Healthcare Timetabling Competition 2024 (IHTC-2024) is a heuristic, local search algorithm that uses multiple neighborhoods and manages hard and soft constraint violations lexicographically. Our approach has been largely structured around the ROAR-NET API specification, although with some modifications focusing on efficiency. The search space consists of both infeasible and feasible solutions. We preprocess the instance to discard some provably infeasible assignments. The algorithm then employs two metaheuristics in sequence: Simulated Annealing followed by Iterated Local Search. Both make use of multiple neighborhoods to navigate the search space and efficiently evaluate moves. Because the algorithm takes parameters as input, it can be run with different parameter values, giving rise to various possible configurations. Our final submission exploits the four thread limit of the competition by running a portfolio of four complementary configurations in parallel and then returning the best solution found. In the first phase of the competition, on the 30 public instances, our algorithm achieved the best results, obtaining 13 of the best-known competition upper bound results. In the second and final phase, on the 30 hidden instances, our algorithm ranked second overall and first in the open-source category.}
}
```

## License

This project is licensed under the [Apache License 2.0](LICENSE).