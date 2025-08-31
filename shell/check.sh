
#!/usr/bin/env bash
set -euo pipefail

echo "Shell checks start"

# Sample quick checks (not exhaustive)
test -f README.md
[ -d shell/data ]

# Exercise 10 expected sum
sum=$(awk '{s+=$1} END{print s}' shell/data/nums.txt)
if [ "$sum" != "20" ]; then
  echo "NG: nums sum expected 20, got $sum"; exit 1
fi

# Exercise 13 top counts should include 'apple'
top=$(tr ' ' '\n' < shell/data/words.txt | awk 'NF{c[$0]++} END{for(k in c)print c[k],k}' | sort -nr | head -n 1 | awk '{print $2}')
[ "$top" = "apple" ] || { echo "NG: top word should be apple"; exit 1; }

echo "Shell checks OK"
