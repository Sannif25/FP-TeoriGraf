"""
Tugas Praktikum 1
Permasalahan: Largest Monotonically Increasing Subsequence (LMIS)

Implementasi Terbaik:
Algoritma Patience Sorting + Binary Search
- Kompleksitas Waktu : O(n log n)
- Kompleksitas Ruang : O(n)
"""

from bisect import bisect_left, bisect_right
import random
import time
from typing import List, Tuple, Union

Number = Union[int, float]


def lmis_binary_search(
    arr: List[Number], strict: bool = True
) -> Tuple[int, List[Number], List[int]]:
    """
    Menyelesaikan LMIS menggunakan Patience Sorting + Binary Search O(n log n).

    Args:
        arr    : Deret angka input
        strict : True untuk Strictly Increasing (<), False untuk Non-Decreasing (<=)

    Returns:
        max_len : Panjang LMIS terpanjang
        seq     : Elemen-elemen LMIS optimal
        indices : Indeks (0-based) elemen LMIS pada deret asli
    """
    n = len(arr)
    if n == 0:
        return 0, [], []

    # tails[k] menyimpan nilai terkecil yang mengakhiri sub-barisan naik panjang k + 1
    tails: List[Number] = []
    # tail_indices[k] menyimpan indeks asli dari tails[k] di array arr
    tail_indices: List[int] = []
    # prev[i] menyimpan indeks elemen sebelumnya pada sub-barisan optimal
    prev = [-1] * n

    for i, val in enumerate(arr):
        # Cari posisi penggantian secara biner: O(log n)
        pos = bisect_left(tails, val) if strict else bisect_right(tails, val)

        if pos == len(tails):
            tails.append(val)
            tail_indices.append(i)
        else:
            tails[pos] = val
            tail_indices[pos] = i

        if pos > 0:
            prev[i] = tail_indices[pos - 1]

    # Rekonstruksi mundur dari elemen terakhir di tail_indices
    indices: List[int] = []
    curr = tail_indices[-1]
    while curr != -1:
        indices.append(curr)
        curr = prev[curr]

    indices.reverse()
    seq = [arr[i] for i in indices]
    return len(seq), seq, indices


def run_case(title: str, arr: List[Number], strict: bool = True) -> None:
    """Menjalankan algoritma LMIS pada satu data uji dan mencetak hasilnya."""
    mode = "Strictly Increasing (<)" if strict else "Non-Decreasing (<=)"
    print("=" * 64)
    print(f"{title}")
    print(f"Mode           : {mode}")
    print(f"Jumlah Data    : {len(arr)} elemen")
    if len(arr) <= 20:
        print(f"Deret Input    : {arr}")
    else:
        print(f"Deret Input    : {arr[:8]} ... {arr[-4:]} (dipersingkat)")
    print("-" * 64)

    t0 = time.perf_counter()
    max_len, seq, indices = lmis_binary_search(arr, strict=strict)
    elapsed_ms = (time.perf_counter() - t0) * 1000

    print(f"Panjang LMIS   : {max_len}")
    if len(seq) <= 20:
        print(f"Hasil LMIS     : {seq}")
        print(f"Indeks Asli    : {indices}")
    else:
        print(f"Hasil LMIS     : {seq[:10]} ... (total {len(seq)} elemen)")
    print(f"Waktu Eksekusi : {elapsed_ms:.4f} ms")
    print()


def main() -> None:
    # Studi Kasus 1: Deret Angka Klasik
    data_klasik = [10, 22, 9, 33, 21, 50, 41, 60, 80]
    run_case("STUDI KASUS 1: Deret Angka Klasik", data_klasik, strict=True)

    # Studi Kasus 2: Tren Penjualan Bulanan (Perbandingan < vs <=)
    data_penjualan = [12, 15, 11, 18, 18, 22, 20, 25, 29, 27]
    run_case(
        "STUDI KASUS 2A: Tren Penjualan Bulanan (Strictly Increasing)",
        data_penjualan,
        strict=True,
    )
    run_case(
        "STUDI KASUS 2B: Tren Penjualan Bulanan (Non-Decreasing)",
        data_penjualan,
        strict=False,
    )

    # Studi Kasus 3: Uji Performa Data Besar (10.000 elemen)
    random.seed(42)
    data_besar = [random.randint(1, 50000) for _ in range(10000)]
    run_case("STUDI KASUS 3: Uji Performa Data Besar (n = 10.000)", data_besar, strict=True)


if __name__ == "__main__":
    main()