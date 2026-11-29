base_str = "7"
score = 8

factor = int(score % 3) + 4
print(factor)

for k in range(1, 6, 2):
	if k > 2 or score % 2 != 0:
		score += int(str(k) + base_str) % (factor ** 2)
		print(score * float("1.5"))
		score = score - 12 if score > 20 else score * 2
	else:
		score -= len(base_str * 5) + k
		print(score // int("3"))

print(str(k) + ". Score end:", score)