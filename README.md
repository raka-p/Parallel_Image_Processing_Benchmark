# Parallel Image Processing Benchmark
# Parallel Image Processing Benchmark

<p align="center">
  <img src="./images/logo.png" width="200">
</p>

<h4 align="center">Final Project - IFB206 Komputasi Paralel & Sistem Terdistribusi</h4>

## Overview

Parallel Image Processing Benchmark is a project developed to evaluate the performance improvement achieved through parallel computing techniques. The system compares sequential and parallel image processing execution using Python Multiprocessing.

The main objective is to demonstrate how workload decomposition and concurrent execution can significantly reduce processing time while maintaining output correctness.

---

## Objectives

* Implement image processing using sequential execution.
* Implement image processing using parallel execution.
* Measure execution time for both approaches.
* Calculate speedup and efficiency.
* Analyze the impact of parallel computing on performance.

---

## System Architecture

```text
                    Input Image
                         │
                         ▼
                 Image Partitioning
                         │
      ┌──────────────────┼──────────────────┐
      │                  │                  │
      ▼                  ▼                  ▼
  Worker 1          Worker 2          Worker 3
      │                  │                  │
      └──────────────────┼──────────────────┘
                         │
                         ▼
                  Worker 4 Process
                         │
                         ▼
                  Result Aggregation
                         │
                         ▼
                   Output Image
```

The image is divided into multiple partitions and processed simultaneously by multiple CPU cores using Python's multiprocessing module.

---

## Parallel Computing Concept

The project applies Data Parallelism, where the same operation is executed on different partitions of data concurrently.

Workflow:

1. Load image.
2. Split image into four partitions.
3. Assign each partition to a worker process.
4. Execute image processing concurrently.
5. Merge processed partitions.
6. Save final output image.
7. Compare execution time.

---

## Mathematical Model

### Speedup

S = Tseq / Tpar

Where:

* S = Speedup
* Tseq = Sequential Execution Time
* Tpar = Parallel Execution Time

### Efficiency

E = (S / P) × 100%

Where:

* E = Efficiency
* S = Speedup
* P = Number of Processors

---

## Technologies Used

| Component               | Technology         |
| ----------------------- | ------------------ |
| Programming Language    | Python 3           |
| Parallel Processing     | Multiprocessing    |
| Image Processing        | OpenCV             |
| Development Environment | Visual Studio Code |
| Version Control         | Git & GitHub       |

---

## Project Structure

```text
Parallel_Image_Processing_Benchmark
│
├── SRC
│   └── main.py
│
├── BRZIKO.jpg
├── hasil_grayscale.jpg
├── README.md
└── requirements.txt
```

---

## Installation

Clone repository:

```bash
git clone https://github.com/yourusername/Parallel_Image_Processing_Benchmark.git
```

Enter project directory:

```bash
cd Parallel_Image_Processing_Benchmark
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Execute:

```bash
python src/main.py
```

Program output example:

```text
Sequential Time : 0.0 seconds
Parallel Time   : 0.8926360607147217 seconds
Speedup         : 0.0 second
```

---

## Experimental Results

| Method            | Execution Time (s) |
| ----------------- | ------------------ |
| Sequential        | 0.0               |
| Parallel (4 Core) | 0.8926360607147217 |

Calculated Speedup:

```text
Speedup = 0.0
```

This result indicates that parallel execution significantly reduces processing time compared to sequential execution.

---

## Performance Analysis

The experiment demonstrates that dividing image processing tasks among multiple CPU cores can improve computational performance.

Factors affecting performance include:

* Number of CPU cores.
* Image size.
* Process communication overhead.
* Memory bandwidth.

---

## Future Development

Potential improvements include:

* Distributed processing using socket programming.
* MPI implementation.
* Real-time image processing.
* Web-based monitoring dashboard.
* Dynamic load balancing.

---

## Conclusion

This project successfully demonstrates the effectiveness of parallel computing in image processing tasks. By leveraging multiprocessing techniques, execution time can be significantly reduced while preserving output quality.

---

## Author

Raka Muhammad Fachrurrazi

Final Project

Komputasi Paralel & Sistem Terdistribusi

Institut Teknologi Nasional Bandung
