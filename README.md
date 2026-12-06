# Compiler papers

[![CI](https://github.com/lorebrada/compiler-papers/actions/workflows/ci.yml/badge.svg)](https://github.com/lorebrada/compiler-papers/actions/workflows/ci.yml)

A reading list of 148 papers on compilers, from the first FORTRAN compiler in 1957 to tensor compilers and machine-learned optimization heuristics, each with a one-line note on what it contributes.

Every entry links to the paper's DOI, its arXiv page or, for the few with neither, a stable copy. `tools/verify.py` checks each link against Crossref or arXiv: the title, the year and the authors have to match the entry, so a typo in a DOI or a misattributed paper fails the build. That check runs every month.

There is a searchable version at **[lorebrada.github.io/compiler-papers](https://lorebrada.github.io/compiler-papers/)**, and new compiler papers on arXiv are collected every week in [`feed/`](feed/) by a script, without curation.

## Contents

- [Parsing and front ends](#parsing-and-front-ends) (7)
- [Data-flow analysis and abstract interpretation](#data-flow-analysis-and-abstract-interpretation) (8)
- [SSA form and dominance](#ssa-form-and-dominance) (14)
- [Scalar optimization](#scalar-optimization) (9)
- [Register allocation](#register-allocation) (10)
- [Instruction selection and scheduling](#instruction-selection-and-scheduling) (7)
- [Loops, dependences, vectorization and the polyhedral model](#loops-dependences-vectorization-and-the-polyhedral-model) (13)
- [Compiler infrastructures and IRs](#compiler-infrastructures-and-irs) (5)
- [JIT compilation and dynamic languages](#jit-compilation-and-dynamic-languages) (11)
- [Garbage collection](#garbage-collection) (7)
- [Verified compilers, translation validation and compiler testing](#verified-compilers-translation-validation-and-compiler-testing) (9)
- [Superoptimization and equality saturation](#superoptimization-and-equality-saturation) (9)
- [Tensor and machine learning compilers](#tensor-and-machine-learning-compilers) (16)
- [GPUs: compilation, binaries and microbenchmarks](#gpus-compilation-binaries-and-microbenchmarks) (12)
- [Machine learning for compilers](#machine-learning-for-compilers) (11)

## Parsing and front ends

- **[The FORTRAN automatic coding system](https://doi.org/10.1145/1455567.1455599)**  
  J. W. Backus, R. J. Beeber, S. Best et al. *Western Joint Computer Conference, 1957*.  
  The first optimizing compiler for a high-level language, built to produce code as fast as hand-written assembly so that programmers would trust it.

- **[On the translation of languages from left to right](https://doi.org/10.1016/S0019-9958(65)90426-2)**  
  Donald E. Knuth. *Information and Control 8(6), 1965*.  
  Introduces LR(k) grammars and the deterministic parsing method behind yacc and most parser generators.

- **[Semantics of context-free languages](https://doi.org/10.1007/BF01692511)**  
  Donald E. Knuth. *Mathematical Systems Theory 2(2), 1968*.  
  Attribute grammars: synthesized and inherited attributes attached to grammar productions, a way to define what a program means alongside its syntax.

- **[An efficient context-free parsing algorithm](https://doi.org/10.1145/362007.362035)**  
  Jay Earley. *Communications of the ACM 13(2), 1970*.  
  Parses any context-free grammar in cubic time in the worst case and linear time for most grammars used in practice.

- **[Top down operator precedence](https://doi.org/10.1145/512927.512931)**  
  Vaughan R. Pratt. *POPL 1973*.  
  Binding powers attached to tokens instead of grammar rules: the expression parser used, in some form, by many hand-written front ends.

- **[Efficient computation of LALR(1) look-ahead sets](https://doi.org/10.1145/69622.357187)**  
  Frank DeRemer and Thomas Pennello. *ACM TOPLAS 4(4), 1982*.  
  Computes LALR(1) look-aheads with relations over the LR(0) automaton, the method used by efficient parser generators.

- **[Parsing expression grammars: a recognition-based syntactic foundation](https://doi.org/10.1145/964001.964011)**  
  Bryan Ford. *POPL 2004*.  
  PEGs: ordered choice instead of ambiguous alternation, so every grammar describes exactly one parser, which packrat parsing runs in linear time.

## Data-flow analysis and abstract interpretation

- **[Control flow analysis](https://doi.org/10.1145/800028.808479)**  
  Frances E. Allen. *Symposium on Compiler Optimization, 1970*.  
  Sets out control flow graphs, dominance and interval analysis as the basis for global optimization.

- **[A unified approach to global program optimization](https://doi.org/10.1145/512927.512945)**  
  Gary A. Kildall. *POPL 1973*.  
  Data-flow analysis as an iterative fixed point over a semilattice, the framework most analyses in compilers still use.

- **[A program data flow analysis procedure](https://doi.org/10.1145/360018.360025)**  
  F. E. Allen and J. Cocke. *Communications of the ACM 19(3), 1976*.  
  Interval-based data-flow analysis: solve the problem on nested regions of the flow graph instead of iterating over all of it.

- **[Global data flow analysis and iterative algorithms](https://doi.org/10.1145/321921.321938)**  
  John B. Kam and Jeffrey D. Ullman. *Journal of the ACM 23(1), 1976*.  
  Bounds the number of passes iterative data-flow analysis needs when blocks are visited in depth-first order.

- **[Abstract interpretation: a unified lattice model for static analysis of programs by construction or approximation of fixpoints](https://doi.org/10.1145/512950.512973)**  
  Patrick Cousot and Radhia Cousot. *POPL 1977*.  
  Static analysis as computation over abstract domains connected to program semantics, with widening to make infinite domains terminate.

- **[Precise interprocedural dataflow analysis via graph reachability](https://doi.org/10.1145/199448.199462)**  
  Thomas Reps, Susan Horwitz and Mooly Sagiv. *POPL 1995*.  
  The IFDS framework: context-sensitive interprocedural analysis of distributive problems reduced to reachability in an exploded graph.

- **[Points-to analysis in almost linear time](https://doi.org/10.1145/237721.237727)**  
  Bjarne Steensgaard. *POPL 1996*.  
  Unification-based pointer analysis with union-find, trading precision for near-linear time on large programs.

- **[Pointer analysis: haven't we solved this problem yet?](https://doi.org/10.1145/379605.379665)**  
  Michael Hind. *PASTE 2001*.  
  A survey of pointer analysis and the trade-offs between precision, scalability and the clients that consume the results.

## SSA form and dominance

- **[A fast algorithm for finding dominators in a flowgraph](https://doi.org/10.1145/357062.357071)**  
  Thomas Lengauer and Robert Endre Tarjan. *ACM TOPLAS 1(1), 1979*.  
  Computes dominators in near-linear time with semidominators and path compression.

- **[The program dependence graph and its use in optimization](https://doi.org/10.1145/24039.24041)**  
  Jeanne Ferrante, Karl J. Ottenstein and Joe D. Warren. *ACM TOPLAS 9(3), 1987*.  
  Represents control and data dependences in one graph, defining control dependence through post-dominance.

- **[Detecting equality of variables in programs](https://doi.org/10.1145/73560.73561)**  
  B. Alpern, M. N. Wegman and F. K. Zadeck. *POPL 1988*.  
  Global value numbering by partitioning SSA values into congruence classes, finding equalities that lexical comparison misses.

- **[Global value numbers and redundant computations](https://doi.org/10.1145/73560.73562)**  
  B. K. Rosen, M. N. Wegman and F. K. Zadeck. *POPL 1988*.  
  Uses value numbers over SSA to find and move redundant computations, the companion to the paper that introduced SSA-based equality detection.

- **[Automatic construction of sparse data flow evaluation graphs](https://doi.org/10.1145/99583.99594)**  
  Jong-Deok Choi, Ron Cytron and Jeanne Ferrante. *POPL 1991*.  
  Sparse evaluation graphs for data-flow problems; also the origin of pruned SSA, which places a phi only where the variable is live.

- **[Efficiently computing static single assignment form and the control dependence graph](https://doi.org/10.1145/115372.115320)**  
  Ron Cytron, Jeanne Ferrante, Barry K. Rosen et al. *ACM TOPLAS 13(4), 1991*.  
  The standard SSA construction: phi functions on the iterated dominance frontier of each variable's assignments, then renaming over the dominator tree.

- **[A simple graph-based intermediate representation](https://doi.org/10.1145/202529.202534)**  
  Cliff Click and Michael Paleczny. *IR 1995*.  
  The sea-of-nodes IR, where control and data are both edges in one graph; used in HotSpot's C2 compiler, Graal and V8's TurboFan.

- **[A correspondence between continuation passing style and static single assignment form](https://doi.org/10.1145/202529.202532)**  
  Richard A. Kelsey. *IR 1995*.  
  Shows that SSA programs can be translated into CPS and back, linking the functional and imperative traditions of compiler IRs.

- **[SSA is functional programming](https://doi.org/10.1145/278283.278285)**  
  Andrew W. Appel. *ACM SIGPLAN Notices 33(4), 1998*.  
  A short essay: SSA is a nested set of functions with phi arguments as parameters, which is why it is so convenient to optimize.

- **[Practical improvements to the construction and destruction of static single assignment form](https://doi.org/10.1002/(SICI)1097-024X(19980710)28:8<859::AID-SPE188>3.0.CO;2-8)**  
  Preston Briggs, Keith D. Cooper, Timothy J. Harvey et al. *Software: Practice and Experience 28(8), 1998*.  
  Semi-pruned SSA and the lost-copy and swap problems that a naive translation out of SSA gets wrong.

- **[Translating out of static single assignment form](https://doi.org/10.1007/3-540-48294-6_13)**  
  Vugranam C. Sreedhar, Roy Dz-Ching Ju, David M. Gillies et al. *SAS 1999*.  
  Converts to conventional SSA before eliminating phis, so that copy insertion is correct after aggressive optimization.

- **[A simple, fast dominance algorithm](https://www.cs.tufts.edu/comp/150FP/archive/keith-cooper/dom14.pdf)**  
  Keith D. Cooper, Timothy J. Harvey and Ken Kennedy. *Rice University, technical report TR-06-33870, 2001*.  
  An iterative dominator algorithm a few lines long, as fast as Lengauer-Tarjan on the flow graphs compilers see, plus a simple way to compute dominance frontiers.

- **[Revisiting out-of-SSA translation for correctness, code quality and efficiency](https://doi.org/10.1109/CGO.2009.19)**  
  Benoit Boissinot, Alain Darte, Fabrice Rastello et al. *CGO 2009*.  
  A correct, fast way to leave SSA form with copies sequentialized and coalesced using value-based interference.

- **[Simple and efficient construction of static single assignment form](https://doi.org/10.1007/978-3-642-37051-9_6)**  
  Matthias Braun, Sebastian Buchwald, Sebastian Hack et al. *CC 2013*.  
  Builds SSA directly from an AST without dominance frontiers by looking up definitions on demand and removing trivial phis.

## Scalar optimization

- **[Global common subexpression elimination](https://doi.org/10.1145/800028.808480)**  
  John Cocke. *Symposium on Compiler Optimization, 1970*.  
  Eliminates recomputation of expressions across basic blocks using available-expressions analysis.

- **[An analysis of inline substitution for a structured programming language](https://doi.org/10.1145/359810.359830)**  
  Robert W. Scheifler. *Communications of the ACM 20(9), 1977*.  
  An early study of inlining as an optimization problem: which calls to expand under a code size budget.

- **[Global optimization by suppression of partial redundancies](https://doi.org/10.1145/359060.359069)**  
  E. Morel and C. Renvoise. *Communications of the ACM 22(2), 1979*.  
  Partial redundancy elimination: insert computations on some paths so that a later computation becomes fully redundant, subsuming loop-invariant code motion.

- **[Constant propagation with conditional branches](https://doi.org/10.1145/103135.103136)**  
  Mark N. Wegman and F. Kenneth Zadeck. *ACM TOPLAS 13(2), 1991*.  
  Sparse conditional constant propagation: discovers constants and unreachable code together, finding more of both than either analysis alone.

- **[Lazy code motion](https://doi.org/10.1145/143095.143136)**  
  Jens Knoop, Oliver Rüthing and Bernhard Steffen. *PLDI 1992*.  
  A PRE placement that is computationally optimal and moves code no earlier than necessary, which keeps register pressure down.

- **[Global code motion/global value numbering](https://doi.org/10.1145/207110.207154)**  
  Cliff Click. *PLDI 1995*.  
  Detach instructions from their blocks, value-number them, then schedule each one in the latest block that is still in the shallowest loop.

- **[Value numbering](https://doi.org/10.1002/(SICI)1097-024X(199706)27:6<701::AID-SPE104>3.0.CO;2-0)**  
  Preston Briggs, Keith D. Cooper and L. Taylor Simpson. *Software: Practice and Experience 27(6), 1997*.  
  Compares hash-based and partition-based value numbering and introduces the dominator-tree walk with a scoped hash table.

- **[Partial redundancy elimination in SSA form](https://doi.org/10.1145/319301.319348)**  
  Robert Kennedy, Sun Chan, Shin-Ming Liu et al. *ACM TOPLAS 21(3), 1999*.  
  SSAPRE: partial redundancy elimination done sparsely on SSA, as implemented in the SGI Pro64 compiler.

- **[Value-based partial redundancy elimination](https://doi.org/10.1007/978-3-540-24723-4_12)**  
  Thomas VanDrunen and Antony L. Hosking. *CC 2004*.  
  GVN-PRE: combines value numbering with partial redundancy elimination so that redundancies between different expressions with the same value are removed.

## Register allocation

- **[Register allocation via coloring](https://doi.org/10.1016/0096-0551(81)90048-5)**  
  Gregory J. Chaitin, Marc A. Auslander, Ashok K. Chandra et al. *Computer Languages 6(1), 1981*.  
  Register allocation as coloring of the interference graph, implemented in IBM's PL.8 compiler.

- **[Register allocation & spilling via graph coloring](https://doi.org/10.1145/800230.806984)**  
  G. J. Chaitin. *SIGPLAN Symposium on Compiler Construction 1982*.  
  Adds spill cost heuristics and coalescing to graph coloring allocation.

- **[Improvements to graph coloring register allocation](https://doi.org/10.1145/177492.177575)**  
  Preston Briggs, Keith D. Cooper and Linda Torczon. *ACM TOPLAS 16(3), 1994*.  
  Optimistic coloring, which defers spill decisions until a node really cannot be colored, and rematerialization of cheap values.

- **[Iterated register coalescing](https://doi.org/10.1145/229542.229546)**  
  Lal George and Andrew W. Appel. *ACM TOPLAS 18(3), 1996*.  
  Interleaves conservative coalescing with simplification, removing many moves without causing spills.

- **[Quality and speed in linear-scan register allocation](https://doi.org/10.1145/277650.277714)**  
  Omri Traub, Glenn Holloway and Michael D. Smith. *PLDI 1998*.  
  Second-chance binpacking: linear-scan allocation that splits lifetimes, approaching graph coloring quality in less time.

- **[Linear scan register allocation](https://doi.org/10.1145/330249.330250)**  
  Massimiliano Poletto and Vivek Sarkar. *ACM TOPLAS 21(5), 1999*.  
  Allocates registers in one pass over live intervals sorted by start point, the default for fast and JIT compilers.

- **[Optimal spilling for CISC machines with few registers](https://doi.org/10.1145/378795.378854)**  
  Andrew W. Appel and Lal George. *PLDI 2001*.  
  Separates spilling from coloring and solves spilling optimally with integer linear programming for x86.

- **[Optimized interval splitting in a linear scan register allocator](https://doi.org/10.1145/1064979.1064998)**  
  Christian Wimmer and Hanspeter Mössenböck. *VEE 2005*.  
  The linear scan allocator of the HotSpot client compiler, with interval splitting and spill placement outside loops.

- **[Register allocation for programs in SSA-form](https://doi.org/10.1007/11688839_20)**  
  Sebastian Hack, Daniel Grund and Gerhard Goos. *CC 2006*.  
  Interference graphs of SSA programs are chordal, so they can be colored optimally in polynomial time once spilling is done.

- **[Linear scan register allocation on SSA form](https://doi.org/10.1145/1772954.1772979)**  
  Christian Wimmer and Michael Franz. *CGO 2010*.  
  Uses SSA properties to build lifetime intervals without data-flow iteration and to resolve phis during allocation.

## Instruction selection and scheduling

- **[Trace scheduling: a technique for global microcode compaction](https://doi.org/10.1109/TC.1981.1675827)**  
  Joseph A. Fisher. *IEEE Transactions on Computers C-30(7), 1981*.  
  Schedules instructions across basic blocks along the most likely path, with compensation code on the side exits; the basis of VLIW compilers.

- **[Efficient instruction scheduling for a pipelined architecture](https://doi.org/10.1145/12276.13312)**  
  Philip B. Gibbons and Steven S. Muchnick. *SIGPLAN Symposium on Compiler Construction 1986*.  
  List scheduling on a dependence DAG with heuristics to avoid pipeline interlocks.

- **[Software pipelining: an effective scheduling technique for VLIW machines](https://doi.org/10.1145/53990.54022)**  
  M. Lam. *PLDI 1988*.  
  Overlaps iterations of a loop with modulo scheduling and modulo variable expansion, as implemented for the Warp machine.

- **[Code generation using tree matching and dynamic programming](https://doi.org/10.1145/69558.75700)**  
  Alfred V. Aho, Mahadevan Ganapathi and Steven W. K. Tjiang. *ACM TOPLAS 11(4), 1989*.  
  Twig: instruction selection by tree pattern matching with costs, choosing the cheapest cover with dynamic programming.

- **[Engineering a simple, efficient code-generator generator](https://doi.org/10.1145/151640.151642)**  
  Christopher W. Fraser, David R. Hanson and Todd A. Proebsting. *ACM LOPLAS 1(3), 1992*.  
  iburg: a small generator of tree-matching instruction selectors, used by the lcc compiler.

- **[Iterative modulo scheduling: an algorithm for software pipelining loops](https://doi.org/10.1145/192724.192731)**  
  B. Ramakrishna Rau. *MICRO 1994*.  
  The practical modulo scheduling algorithm: try increasing initiation intervals and schedule with limited backtracking.

- **[Generalized instruction selection using SSA-graphs](https://doi.org/10.1145/1375657.1375663)**  
  Dietmar Ebner, Florian Brandner, Bernhard Scholz et al. *LCTES 2008*.  
  Instruction selection on whole SSA graphs instead of trees, solved as partitioned boolean quadratic programming.

## Loops, dependences, vectorization and the polyhedral model

- **[The parallel execution of DO loops](https://doi.org/10.1145/360827.360844)**  
  Leslie Lamport. *Communications of the ACM 17(2), 1974*.  
  The hyperplane method: a linear transformation of the iteration space that exposes parallelism in nested loops.

- **[Advanced compiler optimizations for supercomputers](https://doi.org/10.1145/7902.7904)**  
  David A. Padua and Michael J. Wolfe. *Communications of the ACM 29(12), 1986*.  
  A survey of dependence analysis and the loop transformations used to vectorize and parallelize Fortran.

- **[Automatic translation of FORTRAN programs to vector form](https://doi.org/10.1145/29873.29875)**  
  Randy Allen and Ken Kennedy. *ACM TOPLAS 9(4), 1987*.  
  Dependence-based vectorization with the codegen algorithm over strongly connected components of the dependence graph.

- **[More iteration space tiling](https://doi.org/10.1145/76263.76337)**  
  Michael Wolfe. *Supercomputing 1989*.  
  Tiling as a general transformation of the iteration space, for locality and parallelism.

- **[Dataflow analysis of array and scalar references](https://doi.org/10.1007/BF01407931)**  
  Paul Feautrier. *International Journal of Parallel Programming 20(1), 1991*.  
  Exact value-based dependences for affine programs, computed with parametric integer programming.

- **[The Omega test: a fast and practical integer programming algorithm for dependence analysis](https://doi.org/10.1145/125826.125848)**  
  William Pugh. *Supercomputing 1991*.  
  Exact dependence testing with an extension of Fourier-Motzkin elimination to integers, fast enough for production use.

- **[A data locality optimizing algorithm](https://doi.org/10.1145/113445.113449)**  
  Michael E. Wolf and Monica S. Lam. *PLDI 1991*.  
  Unimodular loop transformations plus tiling, chosen with a model of reuse to improve cache locality.

- **[Some efficient solutions to the affine scheduling problem. I. One-dimensional time](https://doi.org/10.1007/BF01407835)**  
  Paul Feautrier. *International Journal of Parallel Programming 21(5), 1992*.  
  Finds affine schedules for polyhedral programs with linear programming, using Farkas' lemma.

- **[Exploiting superword level parallelism with multimedia instruction sets](https://doi.org/10.1145/349299.349320)**  
  Samuel Larsen and Saman Amarasinghe. *PLDI 2000*.  
  SLP vectorization: pack isomorphic scalar instructions in straight-line code into SIMD instructions, without needing loops.

- **[Auto-vectorization of interleaved data for SIMD](https://doi.org/10.1145/1133981.1133997)**  
  Dorit Nuzman, Ira Rosen and Ayal Zaks. *PLDI 2006*.  
  Vectorizes loops over interleaved data with strided accesses by generating permutations, as implemented in GCC.

- **[A practical automatic polyhedral parallelizer and locality optimizer](https://doi.org/10.1145/1375581.1375595)**  
  Uday Bondhugula, Albert Hartono, J. Ramanujam et al. *PLDI 2008*.  
  Pluto: finds tiling hyperplanes that minimize communication and maximize locality, making polyhedral optimization practical.

- **[isl: an integer set library for the polyhedral model](https://doi.org/10.1007/978-3-642-15582-6_49)**  
  Sven Verdoolaege. *ICMS 2010*.  
  The library of integer sets and relations underneath most polyhedral compilers, including Polly and Pluto.

- **[Polly: performing polyhedral optimizations on a low-level intermediate representation](https://doi.org/10.1142/S0129626412500107)**  
  Tobias Grosser, Armin Größlinger and Christian Lengauer. *Parallel Processing Letters 22(4), 2012*.  
  Polyhedral optimization inside LLVM, detecting static control parts in the IR rather than in source code.

## Compiler infrastructures and IRs

- **[LLVM: a compilation framework for lifelong program analysis & transformation](https://doi.org/10.1109/CGO.2004.1281665)**  
  Chris Lattner and Vikram Adve. *CGO 2004*.  
  A typed SSA instruction set used as a persistent representation, so a program can be optimized at compile, link, install and run time.

- **[An intermediate representation for speculative optimizations in a dynamic compiler](https://doi.org/10.1145/2542142.2542143)**  
  Gilles Duboscq, Thomas Würthinger, Lukas Stadler et al. *VMIL 2013*.  
  The Graal IR: a graph-based IR with explicit deoptimization states, so speculative optimizations can fall back to the interpreter.

- **[One VM to rule them all](https://doi.org/10.1145/2509578.2509581)**  
  Thomas Würthinger, Christian Wimmer, Andreas Wöß et al. *Onward! 2013*.  
  Truffle and Graal: write an AST interpreter for a language, and get a JIT compiler from partial evaluation of that interpreter.

- **[Practical partial evaluation for high-performance dynamic language runtimes](https://doi.org/10.1145/3062341.3062381)**  
  Thomas Würthinger, Christian Wimmer, Christian Humer et al. *PLDI 2017*.  
  How Truffle makes the first Futamura projection work in practice, with results for JavaScript, Ruby and R implementations.

- **[MLIR: scaling compiler infrastructure for domain specific computation](https://doi.org/10.1109/CGO51591.2021.9370308)**  
  Chris Lattner, Mehdi Amini, Uday Bondhugula et al. *CGO 2021*.  
  An extensible IR made of dialects with regions and progressive lowering, so domain-specific compilers share infrastructure instead of rebuilding it.

## JIT compilation and dynamic languages

- **[Efficient implementation of the Smalltalk-80 system](https://doi.org/10.1145/800017.800542)**  
  L. Peter Deutsch and Allan M. Schiffman. *POPL 1984*.  
  Dynamic translation of bytecode to native code and inline caching of method lookups, the starting point of modern JITs.

- **[Customization: optimizing compiler technology for SELF, a dynamically-typed object-oriented programming language](https://doi.org/10.1145/73141.74831)**  
  C. Chambers and D. Ungar. *PLDI 1989*.  
  Compiles a separate copy of each method per receiver type, so dynamic dispatch inside it can be resolved statically.

- **[Optimizing dynamically-typed object-oriented languages with polymorphic inline caches](https://doi.org/10.1007/BFb0057013)**  
  Urs Hölzle, Craig Chambers and David Ungar. *ECOOP 1991*.  
  Polymorphic inline caches: speed up dispatch at call sites with several receiver types, and record those types for the optimizer.

- **[Debugging optimized code with dynamic deoptimization](https://doi.org/10.1145/143095.143114)**  
  Urs Hölzle, Craig Chambers and David Ungar. *PLDI 1992*.  
  Deoptimization: rebuild unoptimized frames from optimized code on demand, which later let JITs speculate safely.

- **[Optimizing dynamically-dispatched calls with run-time type feedback](https://doi.org/10.1145/178243.178478)**  
  Urs Hölzle and David Ungar. *PLDI 1994*.  
  Uses receiver types observed at run time to inline dynamically dispatched calls, the core idea of profile-guided JIT compilation.

- **[Adaptive optimization in the Jalapeño JVM](https://doi.org/10.1145/353171.353175)**  
  Matthew Arnold, Stephen Fink, David Grove et al. *OOPSLA 2000*.  
  A sampling-based system that decides which methods to recompile at which optimization level with a cost-benefit model.

- **[The Java HotSpot server compiler](https://usenix.org/event/jvm01/full_papers/paleczny/paleczny.pdf)**  
  Michael Paleczny, Christopher Vick and Cliff Click. *Java Virtual Machine Research and Technology Symposium 2001*.  
  C2: a sea-of-nodes optimizing JIT with speculative optimizations backed by deoptimization.

- **[A brief history of just-in-time](https://doi.org/10.1145/857076.857077)**  
  John Aycock. *ACM Computing Surveys 35(2), 2003*.  
  A survey of run-time compilation from the 1960s to Java, tracing where each JIT technique came from.

- **[Design of the Java HotSpot client compiler for Java 6](https://doi.org/10.1145/1369396.1370017)**  
  Thomas Kotzmann, Christian Wimmer, Hanspeter Mössenböck et al. *ACM TACO 5(1), 2008*.  
  C1, the fast HotSpot JIT: a high-level IR in SSA form, a low-level IR and linear scan register allocation, tuned for compile time.

- **[Tracing the meta-level: PyPy's tracing JIT compiler](https://doi.org/10.1145/1565824.1565827)**  
  Carl Friedrich Bolz, Antonio Cuni, Maciej Fijalkowski et al. *ICOOOLPS 2009*.  
  Traces the interpreter instead of the user program, so any language interpreter written in RPython gets a tracing JIT.

- **[Trace-based just-in-time type specialization for dynamic languages](https://doi.org/10.1145/1542476.1542528)**  
  Andreas Gal, Brendan Eich, Mike Shaver et al. *PLDI 2009*.  
  TraceMonkey: record hot loop traces in JavaScript, specialize them on observed types, and compile them to native code.

## Garbage collection

- **[Recursive functions of symbolic expressions and their computation by machine, Part I](https://doi.org/10.1145/367177.367199)**  
  John McCarthy. *Communications of the ACM 3(4), 1960*.  
  Defines LISP and, along the way, the first garbage collector: mark the reachable cells, then sweep the rest into the free list.

- **[A nonrecursive list compacting algorithm](https://doi.org/10.1145/362790.362798)**  
  C. J. Cheney. *Communications of the ACM 13(11), 1970*.  
  Copying collection with a breadth-first scan of to-space, needing no stack and no extra memory.

- **[On-the-fly garbage collection: an exercise in cooperation](https://doi.org/10.1145/359642.359655)**  
  Edsger W. Dijkstra, Leslie Lamport, A. J. Martin et al. *Communications of the ACM 21(11), 1978*.  
  Tricolor marking concurrent with the program, with a write barrier and a correctness argument.

- **[A real-time garbage collector based on the lifetimes of objects](https://doi.org/10.1145/358141.358147)**  
  Henry Lieberman and Carl Hewitt. *Communications of the ACM 26(6), 1983*.  
  Most objects die young: segregate the heap by age and collect young regions more often.

- **[Generation scavenging: a non-disruptive high performance storage reclamation algorithm](https://doi.org/10.1145/800020.808261)**  
  David Ungar. *SIGSOFT/SIGPLAN Symposium on Practical Software Development Environments 1984*.  
  Generational copying collection with a remembered set, the design behind the young generation in most managed runtimes.

- **[A real-time garbage collector with low overhead and consistent utilization](https://doi.org/10.1145/604131.604155)**  
  David F. Bacon, Perry Cheng and V. T. Rajan. *POPL 2003*.  
  Metronome: time-based scheduling of collector work that guarantees the program a minimum share of every time window.

- **[Garbage-first garbage collection](https://doi.org/10.1145/1029873.1029879)**  
  David Detlefs, Christine Flood, Steve Heller et al. *ISMM 2004*.  
  G1: a region-based collector that evacuates the regions with the most garbage first to meet pause time goals; the default collector in HotSpot since JDK 9.

## Verified compilers, translation validation and compiler testing

- **[Translation validation](https://doi.org/10.1007/BFb0054170)**  
  A. Pnueli, M. Siegel and E. Singerman. *TACAS 1998*.  
  Instead of proving the compiler correct, prove each compilation correct by checking that the output refines the input.

- **[Translation validation for an optimizing compiler](https://doi.org/10.1145/349299.349314)**  
  George C. Necula. *PLDI 2000*.  
  Translation validation applied to GCC's optimizations by inferring simulation relations between the code before and after each pass.

- **[Automatically proving the correctness of compiler optimizations](https://doi.org/10.1145/781131.781156)**  
  Sorin Lerner, Todd Millstein and Craig Chambers. *PLDI 2003*.  
  Cobalt: optimizations written in a domain-specific language whose soundness is discharged automatically by a theorem prover.

- **[Formal verification of a realistic compiler](https://doi.org/10.1145/1538788.1538814)**  
  Xavier Leroy. *Communications of the ACM 52(7), 2009*.  
  CompCert: a C compiler proved correct in Coq, so the generated code behaves as the source program says.

- **[Finding and understanding bugs in C compilers](https://doi.org/10.1145/1993498.1993532)**  
  Xuejun Yang, Yang Chen, Eric Eide et al. *PLDI 2011*.  
  Csmith: random C programs free of undefined behavior used for differential testing, which found hundreds of bugs in GCC and LLVM.

- **[CakeML: a verified implementation of ML](https://doi.org/10.1145/2535838.2535841)**  
  Ramana Kumar, Magnus O. Myreen, Michael Norrish et al. *POPL 2014*.  
  A verified compiler for a subset of Standard ML that is also bootstrapped inside the logic, down to x86 machine code.

- **[Compiler validation via equivalence modulo inputs](https://doi.org/10.1145/2594291.2594334)**  
  Vu Le, Mehrdad Afshari and Zhendong Su. *PLDI 2014*.  
  EMI: mutate the parts of a program that a given input never executes, and the compiled variants must still agree on that input.

- **[Provably correct peephole optimizations with Alive](https://doi.org/10.1145/2737924.2737965)**  
  Nuno P. Lopes, David Menendez, Santosh Nagarakatte et al. *PLDI 2015*.  
  A language for LLVM peephole rewrites checked with an SMT solver, accounting for undefined behavior, poison and undef.

- **[Alive2: bounded translation validation for LLVM](https://doi.org/10.1145/3453483.3454030)**  
  Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur et al. *PLDI 2021*.  
  Checks the output of each LLVM optimization against its input with SMT, finding bugs across the optimizer and in the semantics of the IR itself.

## Superoptimization and equality saturation

- **[Fast decision procedures based on congruence closure](https://doi.org/10.1145/322186.322198)**  
  Greg Nelson and Derek C. Oppen. *Journal of the ACM 27(2), 1980*.  
  Congruence closure over a union-find of terms, the data structure that e-graphs build on.

- **[Superoptimizer: a look at the smallest program](https://doi.org/10.1145/36206.36194)**  
  Henry Massalin. *ASPLOS 1987*.  
  Exhaustive search over instruction sequences for the shortest program computing a function, with fast testing to prune candidates.

- **[Denali: a goal-directed superoptimizer](https://doi.org/10.1145/512529.512566)**  
  Rajeev Joshi, Greg Nelson and Keith Randall. *PLDI 2002*.  
  Superoptimization with an e-graph of equivalent expressions and a SAT solver to find the fastest schedule.

- **[Automatic generation of peephole superoptimizers](https://doi.org/10.1145/1168857.1168906)**  
  Sorav Bansal and Alex Aiken. *ASPLOS 2006*.  
  Learns a database of peephole rewrites offline by superoptimizing instruction sequences harvested from real programs.

- **[Equality saturation: a new approach to optimization](https://doi.org/10.1145/1480881.1480915)**  
  Ross Tate, Michael Stepp, Zachary Tatlock et al. *POPL 2009*.  
  Apply every rewrite at once into an e-graph, then extract the best program, avoiding the phase-ordering problem.

- **[Stochastic superoptimization](https://doi.org/10.1145/2451116.2451150)**  
  Eric Schkufza, Rahul Sharma and Alex Aiken. *ASPLOS 2013*.  
  STOKE: Markov chain Monte Carlo search over x86-64 programs, scored by test cases and then checked for equivalence.

- **[Scaling up superoptimization](https://doi.org/10.1145/2872362.2872387)**  
  Phitchaya Mangpo Phothilimthana, Aditya Thakur, Rastislav Bodik et al. *ASPLOS 2016*.  
  Combines enumerative, stochastic and symbolic search in a cooperative superoptimizer that handles longer code.

- **[Souper: a synthesizing superoptimizer](https://arxiv.org/abs/1711.04422)**  
  Raimondas Sasnauskas, Yang Chen, Peter Collingbourne et al. *arXiv, 2017*.  
  Extracts dataflow fragments from LLVM IR and synthesizes cheaper equivalents with an SMT solver, reporting optimizations LLVM misses.

- **[egg: fast and extensible equality saturation](https://doi.org/10.1145/3434304)**  
  Max Willsey, Chandrakana Nandi, Yisu Remy Wang et al. *POPL 2021*.  
  Rebuilding, which restores e-graph invariants in batches, and e-class analyses: the library that made equality saturation practical.

## Tensor and machine learning compilers

- **[Halide: a language and compiler for optimizing parallelism, locality, and recomputation in image processing pipelines](https://doi.org/10.1145/2491956.2462176)**  
  Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams et al. *PLDI 2013*.  
  Separates the algorithm from its schedule, and searches over schedules for tiling, fusion and parallelism; the model later adopted by TVM.

- **[The tensor algebra compiler](https://doi.org/10.1145/3133901)**  
  Fredrik Kjolstad, Shoaib Kamil, Stephen Chou et al. *OOPSLA 2017*.  
  Generates code for any compound tensor expression over any mix of sparse and dense formats, from iteration lattices.

- **[Learning to optimize tensor programs](https://arxiv.org/abs/1805.08166)**  
  Tianqi Chen, Lianmin Zheng, Eddie Yan et al. *NeurIPS 2018*.  
  AutoTVM: a statistical cost model trained on measurements guides the search over schedules, and transfers across workloads.

- **[TVM: an automated end-to-end optimizing compiler for deep learning](https://arxiv.org/abs/1802.04799)**  
  Tianqi Chen, Thierry Moreau, Ziheng Jiang et al. *OSDI 2018*.  
  Compiles models from graph to operator level for CPUs, GPUs and accelerators, with Halide-style schedules tuned by a learned cost model.

- **[Glow: graph lowering compiler techniques for neural networks](https://arxiv.org/abs/1805.00907)**  
  Nadav Rotem, Jordan Fix, Saleem Abdulrasool et al. *arXiv, 2018*.  
  A two-level IR for neural networks, lowering high-level operators into a small set of linear algebra primitives before code generation.

- **[Tensor comprehensions: framework-agnostic high-performance machine learning abstractions](https://arxiv.org/abs/1802.04730)**  
  Nicolas Vasilache, Oleksandr Zinenko, Theodoros Theodoridis et al. *arXiv, 2018*.  
  A tensor notation compiled through polyhedral scheduling and autotuning into CUDA kernels.

- **[TASO: optimizing deep learning computation with automatic generation of graph substitutions](https://doi.org/10.1145/3341301.3359630)**  
  Zhihao Jia, Oded Padon, James Thomas et al. *SOSP 2019*.  
  Generates candidate graph rewrites automatically, verifies them against operator specifications, and searches over their combinations.

- **[Triton: an intermediate language and compiler for tiled neural network computations](https://doi.org/10.1145/3315508.3329973)**  
  Philippe Tillet, H. T. Kung and David Cox. *MAPL 2019*.  
  Programs operate on blocks of data and the compiler handles memory coalescing, shared memory and tensor cores within each block.

- **[Ansor: generating high-performance tensor programs for deep learning](https://arxiv.org/abs/2006.06762)**  
  Lianmin Zheng, Chengfan Jia, Minmin Sun et al. *OSDI 2020*.  
  Generates the schedule search space from the computation instead of from templates, then samples and fine-tunes with a learned cost model.

- **[Tensor program optimization with probabilistic programs](https://arxiv.org/abs/2205.13603)**  
  Junru Shao, Xiyou Zhou, Siyuan Feng et al. *NeurIPS 2022*.  
  MetaSchedule: the search space is written as a probabilistic program of schedule transformations, mixing manual and automatic tuning.

- **[Hidet: task-mapping programming paradigm for deep learning tensor programs](https://doi.org/10.1145/3575693.3575702)**  
  Yaoyao Ding, Cody Hao Yu, Bojian Zheng et al. *ASPLOS 2023*.  
  Task mappings let kernel authors express fine-grained assignment of work to threads, with post-scheduling fusion of the surrounding operators.

- **[TensorIR: an abstraction for automatic tensorized program optimization](https://doi.org/10.1145/3575693.3576933)**  
  Siyuan Feng, Bohan Hou, Hongyi Jin et al. *ASPLOS 2023*.  
  Blocks as the unit of computation in TVM's IR, so that hardware tensor instructions can be matched and scheduled automatically.

- **[Graphene: an IR for optimized tensor computations on GPUs](https://doi.org/10.1145/3582016.3582018)**  
  Bastian Hagedorn, Bin Fan, Hanfeng Chen et al. *ASPLOS 2023*.  
  Represents data layouts and their mapping to threads as first-class shaped tensors, enough to express tensor core kernels at hand-tuned speed.

- **[PyTorch 2: faster machine learning through dynamic Python bytecode transformation and graph compilation](https://doi.org/10.1145/3620665.3640366)**  
  Jason Ansel, Edward Yang, Horace He et al. *ASPLOS 2024*.  
  TorchDynamo captures graphs by rewriting Python bytecode with guards, and TorchInductor compiles them, mostly into Triton kernels.

- **[ThunderKittens: simple, fast, and adorable AI kernels](https://arxiv.org/abs/2410.20399)**  
  Benjamin F. Spector, Simran Arora, Aaryan Singhal et al. *arXiv, 2024*.  
  An embedded C++ DSL built around 16x16 register tiles, showing that a small set of tile primitives covers state-of-the-art GPU kernels.

- **[Mirage: a multi-level superoptimizer for tensor programs](https://arxiv.org/abs/2405.05751)**  
  Mengdi Wu, Xinhao Cheng, Shengyu Liu et al. *arXiv, 2024*.  
  Superoptimization across the kernel, thread block and thread levels of a GPU program at once, with probabilistic equivalence checking.

## GPUs: compilation, binaries and microbenchmarks

- **[Benchmarking GPUs to tune dense linear algebra](https://doi.org/10.1109/SC.2008.5214359)**  
  Vasily Volkov and James W. Demmel. *SC 2008*.  
  Microbenchmarks of GPU latency and bandwidth, and matrix multiplication written to use registers rather than occupancy for speed.

- **[OpenMP to GPGPU: a compiler framework for automatic translation and optimization](https://doi.org/10.1145/1504176.1504194)**  
  Seyong Lee, Seung-Jai Min and Rudolf Eigenmann. *PPoPP 2009*.  
  Translates OpenMP programs to CUDA with transformations for coalescing and loop collapsing, an early compiler-driven path onto GPUs.

- **[Roofline: an insightful visual performance model for multicore architectures](https://doi.org/10.1145/1498765.1498785)**  
  Samuel Williams, Andrew Waterman and David Patterson. *Communications of the ACM 52(4), 2009*.  
  Bounds attainable performance by peak compute and by memory bandwidth times arithmetic intensity; the first model to reach for when tuning a kernel.

- **[Ocelot: a dynamic optimization framework for bulk-synchronous applications in heterogeneous systems](https://doi.org/10.1145/1854273.1854318)**  
  Gregory Diamos, Andrew Kerr, Sudhakar Yalamanchili et al. *PACT 2010*.  
  A dynamic compiler for PTX that runs CUDA programs on CPUs and other GPUs, treating PTX as a portable IR.

- **[Singe: leveraging warp specialization for high performance on GPUs](https://doi.org/10.1145/2555243.2555258)**  
  Michael Bauer, Sean Treichler and Alex Aiken. *PPoPP 2014*.  
  A compiler that assigns different work to different warps of a thread block, the warp specialization technique later central to Hopper kernels.

- **[Dissecting the NVIDIA Volta GPU architecture via microbenchmarking](https://arxiv.org/abs/1804.06826)**  
  Zhe Jia, Marco Maggioni, Benjamin Staiger et al. *arXiv, 2018*.  
  Instruction encoding, latencies, cache geometry and register bank conflicts of Volta, measured with microbenchmarks and SASS-level code.

- **[Decoding CUDA binary](https://doi.org/10.1109/CGO.2019.8661186)**  
  Ari B. Hayes, Fei Hua, Jin Huang et al. *CGO 2019*.  
  Recovers the undocumented SASS instruction encodings of several NVIDIA architectures automatically, using the vendor's disassembler as an oracle.

- **[NVBit: a dynamic binary instrumentation framework for NVIDIA GPUs](https://doi.org/10.1145/3352460.3358307)**  
  Oreste Villa, Mark Stephenson, David Nellans et al. *MICRO 2019*.  
  Instruments SASS at run time without recompilation, by injecting calls to device functions around chosen instructions.

- **[Demystifying the NVIDIA Ampere architecture through microbenchmarking and instruction-level analysis](https://arxiv.org/abs/2208.11174)**  
  Hamdy Abdelkhalik, Yehia Arafa, Nandakishore Santhi et al. *arXiv, 2022*.  
  Measures the latency of PTX and SASS instructions on Ampere, including tensor core instructions, and maps PTX to the SASS it compiles to.

- **[CuAsmRL: optimizing GPU SASS schedules via deep reinforcement learning](https://doi.org/10.1145/3696443.3708943)**  
  Guoliang He and Eiko Yoneki. *CGO 2025*.  
  Reorders the SASS instructions of compiled kernels with a reinforcement learning agent, speeding them up after the compiler has finished.

- **[Dissecting the NVIDIA Hopper architecture through microbenchmarking and multiple level analysis](https://arxiv.org/abs/2501.12084)**  
  Weile Luo, Ruibo Fan, Zeyu Li et al. *arXiv, 2025*.  
  Microbenchmarks of Hopper's tensor cores, distributed shared memory and dynamic programming instructions, compared with Ampere and Ada.

- **[Optimal software pipelining and warp specialization for tensor core GPUs](https://arxiv.org/abs/2512.18134)**  
  Rupanshu Soi, Rohan Yadav, Fredrik Kjolstad et al. *arXiv, 2025*.  
  Twill: finds software pipelining and warp specialization schedules for tensor core kernels with a constraint solver instead of hand-written heuristics.

## Machine learning for compilers

- **[Meta optimization: improving compiler heuristics with machine learning](https://doi.org/10.1145/781131.781141)**  
  Mark Stephenson, Saman Amarasinghe, Martin Martin et al. *PLDI 2003*.  
  Evolves compiler priority functions such as those for hyperblock formation and register allocation with genetic programming.

- **[Milepost GCC: machine learning enabled self-tuning compiler](https://doi.org/10.1007/s10766-010-0161-2)**  
  Grigori Fursin, Yuriy Kashnikov, Abdul Wahid Memon et al. *International Journal of Parallel Programming 39(3), 2011*.  
  Extracts program features inside GCC and predicts good optimization flags per program from previously tuned ones.

- **[OpenTuner: an extensible framework for program autotuning](https://doi.org/10.1145/2628071.2628092)**  
  Jason Ansel, Shoaib Kamil, Kalyan Veeramachaneni et al. *PACT 2014*.  
  An autotuning framework that runs an ensemble of search techniques and shifts effort to whichever is finding improvements.

- **[End-to-end deep learning of optimization heuristics](https://doi.org/10.1109/PACT.2017.24)**  
  Chris Cummins, Pavlos Petoumenos, Zheng Wang et al. *PACT 2017*.  
  DeepTune: learns compiler heuristics directly from source tokens instead of from hand-designed features.

- **[ProGraML: graph-based deep learning for program optimization and analysis](https://arxiv.org/abs/2003.10536)**  
  Chris Cummins, Zacharias V. Fisches, Tal Ben-Nun et al. *arXiv; revised for ICML 2021, 2020*.  
  A graph of control, data and call flow over compiler IR, used with graph neural networks to learn data-flow analyses.

- **[NeuroVectorizer: end-to-end vectorization with deep reinforcement learning](https://doi.org/10.1145/3368826.3377928)**  
  Ameer Haj-Ali, Nesreen K. Ahmed, Ted Willke et al. *CGO 2020*.  
  Predicts vectorization and interleaving factors for loops with reinforcement learning on code embeddings.

- **[MLGO: a machine learning guided compiler optimizations framework](https://arxiv.org/abs/2101.04808)**  
  Mircea Trofin, Yundi Qian, Eugene Brevdo et al. *arXiv, 2021*.  
  Replaces LLVM's inlining-for-size heuristic with a trained policy, deployed in production builds.

- **[CompilerGym: robust, performant compiler optimization environments for AI research](https://doi.org/10.1109/CGO53902.2022.9741258)**  
  Chris Cummins, Bram Wasti, Jiadong Guo et al. *CGO 2022*.  
  Gym-style environments for compiler decisions such as LLVM pass ordering, so that machine learning research on compilers is reproducible.

- **[Large language models for compiler optimization](https://arxiv.org/abs/2309.07062)**  
  Chris Cummins, Volker Seeker, Dejan Grubisic et al. *arXiv, 2023*.  
  Trains a transformer to choose LLVM pass lists that reduce code size, predicting the instruction counts and optimized IR as auxiliary tasks.

- **[Meta large language model compiler: foundation models of compiler optimization](https://arxiv.org/abs/2407.02524)**  
  Chris Cummins, Volker Seeker, Dejan Grubisic et al. *arXiv, 2024*.  
  Code Llama models further trained on LLVM IR and assembly to emulate the compiler, tune flags and disassemble.

- **[KernelBench: can LLMs write efficient GPU kernels?](https://arxiv.org/abs/2502.10517)**  
  Anne Ouyang, Simon Guo, Simran Arora et al. *arXiv, 2025*.  
  250 PyTorch workloads that a model must reimplement as faster correct kernels, measured against the PyTorch reference.

## Adding a paper

Add a `[[paper]]` table to `papers.toml`. The comment at the top of that file lists the fields. Then:

```
python tools/verify.py the-new-id     # check it against Crossref or arXiv
python tools/build.py                 # regenerate this README
python -m pytest                      # schema and build tests
```

A paper belongs here if people still read it to understand how compilers work today, or if it is where an idea that is now standard first appeared.

## License

The list and the tools are MIT licensed. The papers belong to their authors and publishers.
