import math
import matplotlib.pyplot as plt


def original_series(N):
    total = 0.0
    sums = []
    for n in range(1, N + 1):
        total += (-1) ** (n + 1) / n
        sums.append(total)
    return sums


def rearranged_series_terms(p, q, num_terms):
    pos_terms = []
    neg_terms = []
    k = 1
    while len(pos_terms) < num_terms or len(neg_terms) < num_terms:
        pos_terms.append(1 / (2 * k - 1))
        neg_terms.append(-1 / (2 * k))
        k += 1

    rearranged = []
    idx_pos, idx_neg = 0, 0
    while len(rearranged) < num_terms:
        for _ in range(p):
            if len(rearranged) < num_terms and idx_pos < len(pos_terms):
                rearranged.append(pos_terms[idx_pos])
                idx_pos += 1
        for _ in range(q):
            if len(rearranged) < num_terms and idx_neg < len(neg_terms):
                rearranged.append(neg_terms[idx_neg])
                idx_neg += 1
    return rearranged


def rearranged_partial_sums(p, q, num_terms):
    terms = rearranged_series_terms(p, q, num_terms)
    sums = []
    total = 0.0
    for t in terms:
        total += t
        sums.append(total)
    return sums


N = 1000
ln2 = math.log(2)

orig_sums = original_series(N)

p = int(input("p: "))
q = int(input("q: "))

first_sums = rearranged_partial_sums(p, q, N)
second_sums = rearranged_partial_sums(q, p, N)

plt.figure(figsize=(10, 6))
plt.plot(range(1, N + 1), orig_sums, label='Original (p=1,q=1)')
plt.plot(range(1, N + 1), first_sums, label=f'Rearranged p={p},q={q}')
plt.plot(range(1, N + 1), second_sums, label=f'Rearranged p={q},q={p}')
plt.axhline(y=ln2, color='black', linestyle='--', label='ln(2)')
plt.xlabel('Number of terms')
plt.ylabel('Partial sum')
plt.legend()
plt.title('Effect of Rearrangement on Alternating Harmonic Series')
plt.show()