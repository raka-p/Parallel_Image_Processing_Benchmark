import cv2
import time
import multiprocessing as mp


def grayscale_part(part):
    """
    Fungsi yang dijalankan oleh setiap worker
    """
    return cv2.cvtColor(part, cv2.COLOR_BGR2GRAY)


if __name__ == "__main__":

    print("=" * 50)
    print("PARALLEL IMAGE PROCESSING BENCHMARK")
    print("=" * 50)

    # ==========================
    # Load Image
    # ==========================
    img = cv2.imread("citylight.jpg")

    if img is None:
        print("ERROR: citylight.jpg tidak ditemukan")
        exit()

    h = img.shape[0]

    # Bagi gambar menjadi 4 bagian
    parts = [
        img[i * h // 4:(i + 1) * h // 4]
        for i in range(4)
    ]

    # ==========================
    # SEQUENTIAL PROCESSING
    # ==========================
    start_seq = time.perf_counter()

    sequential_result = []

    for part in parts:
        gray = grayscale_part(part)
        sequential_result.append(gray)

    end_seq = time.perf_counter()

    sequential_time = end_seq - start_seq

    # ==========================
    # PARALLEL PROCESSING
    # ==========================
    start_par = time.perf_counter()

    with mp.Pool(processes=4) as pool:
        parallel_result = pool.map(grayscale_part, parts)

    end_par = time.perf_counter()

    parallel_time = end_par - start_par

    # ==========================
    # PERFORMANCE METRICS
    # ==========================
    speedup = (
        sequential_time / parallel_time
        if parallel_time > 0
        else 0
    )

    efficiency = (
        speedup / 4
    ) * 100

    # ==========================
    # GABUNGKAN HASIL
    # ==========================
    grayscale_result = cv2.vconcat(parallel_result)

    cv2.imwrite(
        "hasil_grayscale.jpg",
        grayscale_result
    )

    # ==========================
    # OUTPUT BENCHMARK
    # ==========================
    print("\nHASIL BENCHMARK")
    print("-" * 50)

    print(
        f"Sequential Time : {sequential_time:.6f} detik"
    )

    print(
        f"Parallel Time   : {parallel_time:.6f} detik"
    )

    print(
        f"Speedup         : {speedup:.2f}x"
    )

    print(
        f"Efficiency      : {efficiency:.2f}%"
    )

    print("-" * 50)

    # ==========================
    # TAMPILKAN HASIL
    # ==========================
    cv2.imshow(
        "Hasil GrayScale",
        grayscale_result
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()