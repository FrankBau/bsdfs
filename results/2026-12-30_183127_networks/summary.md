# 2026-12-30_183127_networks

`python networks.py`

Started 2026-12-30 18:31:27; Python 3.14.5, NumPy 2.4.6, NetworkX 3.7, git 7a2175b, Intel(R) Core(TM) i7-14700K, Windows-11-10.0.26300-SP0.

k = 3..15, 250 pairs per network and k (seed 42), at most 100,000 paths per run (timed also at the first 100, 1,000, 10,000), a time budget of 14,400 s per network and k.

```
20 networks, 8 at a time, pinned to logical CPUs 0 2 4 6 8 10 12 14; output in C:\Users\frank\OneDrive\2026-12_bsdfs\code\results\2026-12-30_183127_networks
RD roadNet-PA: n=1,088,092 m=3,083,796, loaded in 1.1 s; cpu 8
k= 3: 250 of 250 pairs (15,951,289 drawn; dist 1:50 2:82 3:118), 347 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.57 (at the caps 1e2/1e3/1e4: 0.57/0.57/0.57) in 0 s
k= 4: 250 of 250 pairs (9,121,318 drawn; dist 1:25 2:44 3:73 4:108), 440 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.66 (at the caps 1e2/1e3/1e4: 0.66/0.66/0.66) in 0 s
k= 5: 250 of 250 pairs (5,692,389 drawn; dist 1:16 2:24 3:47 4:70 5:93), 580 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.81 (at the caps 1e2/1e3/1e4: 0.81/0.81/0.81) in 0 s
k= 6: 250 of 250 pairs (3,894,304 drawn; dist 1:9 2:18 3:30 4:48 5:63 6:82), 949 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.99 (at the caps 1e2/1e3/1e4: 0.99/0.99/0.99) in 0 s
k= 7: 250 of 250 pairs (2,928,910 drawn; dist 1:6 2:14 3:20 4:35 5:49 6:55 7:71), 1,359 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.22 (at the caps 1e2/1e3/1e4: 1.22/1.22/1.22) in 0 s
k= 8: 250 of 250 pairs (2,205,821 drawn; dist 1:4 2:8 3:17 4:26 5:37 6:41 7:50 8:67), 2,192 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.44 (at the caps 1e2/1e3/1e4: 1.44/1.44/1.44) in 0 s
k= 9: 250 of 250 pairs (1,671,455 drawn; dist 1:2 2:6 3:12 4:20 5:29 6:28 7:39 8:51 9:63), 3,383 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.87 (at the caps 1e2/1e3/1e4: 1.87/1.87/1.87) in 0 s
k=10: 250 of 250 pairs (1,292,250 drawn; dist 1:1 2:4 3:10 4:18 5:25 6:23 7:28 8:45 9:42 10:54), 6,183 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.14 (at the caps 1e2/1e3/1e4: 2.14/2.14/2.14) in 0 s
k=11: 250 of 250 pairs (1,037,151 drawn; dist 1:1 2:3 3:10 4:13 5:19 6:19 7:23 8:37 9:34 10:46 11:45), 10,978 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.49 (at the caps 1e2/1e3/1e4: 2.50/2.49/2.49) in 0 s
k=12: 250 of 250 pairs (852,618 drawn; dist 1:1 2:3 3:8 4:11 5:15 6:17 7:21 8:32 9:25 10:38 11:37 12:42), 20,191 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.02 (at the caps 1e2/1e3/1e4: 2.96/3.02/3.02) in 1 s
k=13: 250 of 250 pairs (652,632 drawn; dist 2:3 3:7 4:7 5:13 6:9 7:18 8:21 9:19 10:28 11:33 12:30 13:62), 28,173 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.40 (at the caps 1e2/1e3/1e4: 3.34/3.40/3.40) in 1 s
k=14: 250 of 250 pairs (520,931 drawn; dist 2:3 3:4 4:7 5:8 6:8 7:16 8:18 9:17 10:20 11:21 12:30 13:51 14:47), 49,349 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.78 (at the caps 1e2/1e3/1e4: 3.67/3.78/3.78) in 1 s
k=15: 250 of 250 pairs (422,890 drawn; dist 2:1 3:4 4:5 5:6 6:8 7:13 8:18 9:14 10:14 11:19 12:27 13:41 14:37 15:43), 82,084 paths, 0 capped, 0 mismatches, speed-up S/I geo 4.36 (at the caps 1e2/1e3/1e4: 4.20/4.35/4.36) in 2 s
R1 roadNet-TX: n=1,379,917 m=3,843,320, loaded in 1.3 s; cpu 6
k= 3: 250 of 250 pairs (22,473,786 drawn; dist 1:48 2:75 3:127), 335 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.56 (at the caps 1e2/1e3/1e4: 0.56/0.56/0.56) in 0 s
k= 4: 250 of 250 pairs (11,823,280 drawn; dist 1:21 2:43 3:73 4:113), 418 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.65 (at the caps 1e2/1e3/1e4: 0.65/0.65/0.65) in 0 s
k= 5: 250 of 250 pairs (7,597,711 drawn; dist 1:13 2:27 3:49 4:77 5:84), 575 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.77 (at the caps 1e2/1e3/1e4: 0.77/0.77/0.77) in 0 s
k= 6: 250 of 250 pairs (5,232,762 drawn; dist 1:10 2:16 3:30 4:51 5:63 6:80), 859 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.96 (at the caps 1e2/1e3/1e4: 0.96/0.96/0.96) in 0 s
k= 7: 250 of 250 pairs (3,787,830 drawn; dist 1:9 2:13 3:17 4:38 5:42 6:49 7:82), 1,271 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.11 (at the caps 1e2/1e3/1e4: 1.11/1.11/1.11) in 0 s
k= 8: 250 of 250 pairs (2,560,803 drawn; dist 1:7 2:7 3:10 4:27 5:26 6:38 7:57 8:78), 1,877 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.33 (at the caps 1e2/1e3/1e4: 1.33/1.33/1.33) in 0 s
k= 9: 250 of 250 pairs (1,879,818 drawn; dist 1:2 2:5 3:6 4:23 5:16 6:31 7:44 8:62 9:61), 3,272 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.67 (at the caps 1e2/1e3/1e4: 1.67/1.67/1.67) in 0 s
k=10: 250 of 250 pairs (1,436,553 drawn; dist 1:1 2:3 3:5 4:16 5:10 6:27 7:33 8:52 9:45 10:58), 4,933 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.97 (at the caps 1e2/1e3/1e4: 1.97/1.97/1.97) in 0 s
k=11: 250 of 250 pairs (1,171,209 drawn; dist 2:3 3:4 4:15 5:10 6:22 7:25 8:42 9:33 10:49 11:47), 9,190 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.39 (at the caps 1e2/1e3/1e4: 2.39/2.39/2.39) in 0 s
k=12: 250 of 250 pairs (985,803 drawn; dist 2:3 3:2 4:12 5:10 6:19 7:23 8:33 9:25 10:39 11:37 12:47), 16,219 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.69 (at the caps 1e2/1e3/1e4: 2.69/2.69/2.69) in 0 s
k=13: 250 of 250 pairs (822,365 drawn; dist 2:3 3:2 4:9 5:7 6:13 7:20 8:28 9:22 10:30 11:34 12:40 13:42), 26,284 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.04 (at the caps 1e2/1e3/1e4: 3.02/3.04/3.04) in 1 s
k=14: 250 of 250 pairs (709,549 drawn; dist 2:2 3:2 4:5 5:6 6:10 7:19 8:22 9:19 10:24 11:28 12:40 13:36 14:37), 37,827 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.56 (at the caps 1e2/1e3/1e4: 3.52/3.56/3.56) in 1 s
k=15: 250 of 250 pairs (550,336 drawn; dist 2:2 3:2 4:4 5:4 6:9 7:15 8:19 9:18 10:16 11:25 12:36 13:26 14:31 15:43), 87,433 paths, 0 capped, 0 mismatches, speed-up S/I geo 4.07 (at the caps 1e2/1e3/1e4: 4.03/4.07/4.07) in 2 s
R0 roadNet-CA: n=1,965,206 m=5,533,214, loaded in 1.7 s; cpu 4
k= 3: 250 of 250 pairs (28,167,520 drawn; dist 1:44 2:79 3:127), 333 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.57 (at the caps 1e2/1e3/1e4: 0.57/0.57/0.57) in 0 s
k= 4: 250 of 250 pairs (16,076,294 drawn; dist 1:31 2:46 3:68 4:105), 443 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.66 (at the caps 1e2/1e3/1e4: 0.66/0.66/0.66) in 0 s
k= 5: 250 of 250 pairs (10,394,614 drawn; dist 1:21 2:32 3:50 4:75 5:72), 637 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.80 (at the caps 1e2/1e3/1e4: 0.80/0.80/0.80) in 0 s
k= 6: 250 of 250 pairs (7,466,804 drawn; dist 1:14 2:20 3:28 4:55 5:53 6:80), 885 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.96 (at the caps 1e2/1e3/1e4: 0.96/0.96/0.96) in 0 s
k= 7: 250 of 250 pairs (5,208,255 drawn; dist 1:9 2:12 3:16 4:41 5:38 6:59 7:75), 1,294 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.20 (at the caps 1e2/1e3/1e4: 1.20/1.20/1.20) in 0 s
k= 8: 250 of 250 pairs (3,775,663 drawn; dist 1:8 2:8 3:13 4:33 5:25 6:46 7:56 8:61), 1,861 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.42 (at the caps 1e2/1e3/1e4: 1.42/1.42/1.42) in 0 s
k= 9: 250 of 250 pairs (2,944,644 drawn; dist 1:7 2:7 3:8 4:25 5:23 6:36 7:42 8:47 9:55), 3,147 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.76 (at the caps 1e2/1e3/1e4: 1.76/1.76/1.76) in 0 s
k=10: 250 of 250 pairs (2,185,899 drawn; dist 1:5 2:6 3:7 4:17 5:16 6:27 7:29 8:40 9:46 10:57), 5,703 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.16 (at the caps 1e2/1e3/1e4: 2.16/2.16/2.16) in 0 s
k=11: 250 of 250 pairs (1,701,898 drawn; dist 1:5 2:4 3:6 4:15 5:13 6:20 7:26 8:34 9:37 10:37 11:53), 10,906 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.52 (at the caps 1e2/1e3/1e4: 2.51/2.52/2.52) in 0 s
k=12: 250 of 250 pairs (1,416,457 drawn; dist 1:4 2:4 3:5 4:14 5:9 6:17 7:22 8:28 9:34 10:29 11:46 12:38), 18,440 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.03 (at the caps 1e2/1e3/1e4: 2.99/3.03/3.03) in 0 s
k=13: 250 of 250 pairs (1,171,809 drawn; dist 1:4 2:4 3:4 4:11 5:6 6:15 7:18 8:23 9:27 10:24 11:38 12:28 13:48), 36,263 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.37 (at the caps 1e2/1e3/1e4: 3.29/3.37/3.37) in 1 s
k=14: 250 of 250 pairs (944,354 drawn; dist 1:4 2:3 3:3 4:8 5:5 6:11 7:13 8:13 9:22 10:20 11:32 12:24 13:39 14:53), 69,998 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.71 (at the caps 1e2/1e3/1e4: 3.60/3.71/3.71) in 2 s
k=15: 250 of 250 pairs (811,531 drawn; dist 1:4 2:2 3:3 4:7 5:4 6:9 7:11 8:12 9:21 10:16 11:27 12:20 13:36 14:43 15:35), 123,227 paths, 0 capped, 0 mismatches, speed-up S/I geo 4.26 (at the caps 1e2/1e3/1e4: 4.04/4.25/4.26) in 3 s
PC patentcite: n=3,774,768 m=16,518,947, loaded in 6.1 s; cpu 2
k= 3: 250 of 250 pairs (12,139,406 drawn; dist 1:16 2:60 3:174), 388 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.35 (at the caps 1e2/1e3/1e4: 0.35/0.35/0.35) in 0 s
k= 4: 250 of 250 pairs (4,717,010 drawn; dist 1:6 2:25 3:69 4:150), 613 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.45 (at the caps 1e2/1e3/1e4: 0.45/0.45/0.45) in 0 s
k= 5: 250 of 250 pairs (2,178,276 drawn; dist 1:2 2:9 3:33 4:75 5:131), 1,324 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.64 (at the caps 1e2/1e3/1e4: 0.64/0.64/0.64) in 1 s
k= 6: 250 of 250 pairs (1,283,602 drawn; dist 1:2 2:5 3:18 4:45 5:76 6:104), 2,811 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.92 (at the caps 1e2/1e3/1e4: 0.92/0.92/0.92) in 2 s
k= 7: 250 of 250 pairs (919,816 drawn; dist 1:2 2:2 3:12 4:31 5:53 6:76 7:74), 7,166 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.40 (at the caps 1e2/1e3/1e4: 1.38/1.39/1.40) in 7 s
k= 8: 250 of 250 pairs (719,007 drawn; dist 1:1 3:9 4:22 5:42 6:62 7:59 8:55), 10,561 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.85 (at the caps 1e2/1e3/1e4: 1.82/1.85/1.85) in 14 s
k= 9: 250 of 250 pairs (650,201 drawn; dist 1:1 3:8 4:19 5:36 6:60 7:52 8:46 9:28), 6,329 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.66 (at the caps 1e2/1e3/1e4: 2.58/2.65/2.66) in 33 s
k=10: 250 of 250 pairs (612,549 drawn; dist 1:1 3:7 4:18 5:34 6:55 7:45 8:43 9:27 10:20), 8,559 paths, 0 capped, 0 mismatches, speed-up S/I geo 3.63 (at the caps 1e2/1e3/1e4: 3.46/3.62/3.63) in 61 s
k=11: 250 of 250 pairs (590,362 drawn; dist 1:1 3:7 4:17 5:34 6:51 7:44 8:41 9:27 10:19 11:9), 10,001 paths, 0 capped, 0 mismatches, speed-up S/I geo 4.92 (at the caps 1e2/1e3/1e4: 4.67/4.90/4.92) in 117 s
k=12: 250 of 250 pairs (585,083 drawn; dist 1:1 3:7 4:17 5:34 6:50 7:43 8:41 9:27 10:19 11:9 12:2), 11,162 paths, 0 capped, 0 mismatches, speed-up S/I geo 6.54 (at the caps 1e2/1e3/1e4: 6.19/6.51/6.54) in 204 s
k=13: 250 of 250 pairs (584,934 drawn; dist 1:1 3:7 4:17 5:34 6:50 7:43 8:41 9:27 10:18 11:9 12:2 13:1), 12,265 paths, 0 capped, 0 mismatches, speed-up S/I geo 8.34 (at the caps 1e2/1e3/1e4: 7.86/8.29/8.34) in 334 s
k=14: 250 of 250 pairs (581,367 drawn; dist 1:1 3:7 4:17 5:34 6:50 7:43 8:40 9:27 10:18 11:9 12:2 13:1 14:1), 12,979 paths, 0 capped, 0 mismatches, speed-up S/I geo 10.10 (at the caps 1e2/1e3/1e4: 9.48/10.03/10.10) in 509 s
k=15: 250 of 250 pairs (577,635 drawn; dist 1:1 3:7 4:17 5:34 6:49 7:43 8:40 9:27 10:18 11:9 12:2 13:1 14:1 15:1), 12,769 paths, 0 capped, 0 mismatches, speed-up S/I geo 11.41 (at the caps 1e2/1e3/1e4: 10.74/11.33/11.41) in 664 s
PL soc-pokec-relationships: n=1,632,803 m=30,622,564, loaded in 6.6 s; cpu 4
k= 3: 250 of 250 pairs (17,740 drawn; dist 1:1 2:3 3:246), 681 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.49 (at the caps 1e2/1e3/1e4: 0.49/0.49/0.49) in 0 s
k= 4: 250 of 250 pairs (1,445 drawn; dist 3:26 4:224), 3,303 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.87 (at the caps 1e2/1e3/1e4: 0.87/0.87/0.87) in 9 s
k= 5: 250 of 250 pairs (512 drawn; dist 3:7 4:75 5:168), 77,504 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.19 (at the caps 1e2/1e3/1e4: 1.05/1.15/1.19) in 150 s
k= 6: 250 of 250 pairs (353 drawn; dist 3:6 4:49 5:106 6:89), 2,309,109 paths, 13 capped, 0 mismatches, speed-up S/I geo 1.83 (at the caps 1e2/1e3/1e4: 0.98/1.26/1.63) in 2,840 s
k= 7: 217 of 250 pairs (332 drawn; dist 3:6 4:44 5:99 6:84 7:17), 9,211,053 paths, 71 capped, 0 mismatches, speed-up S/I geo 4.23 (at the caps 1e2/1e3/1e4: 1.09/1.45/2.66) in 14,499 s
k=7: time budget used up after 217 of 250 pairs; the larger k are skipped
HUi zhishi-hudong-internallink: n=1,974,655 m=14,682,258, loaded in 3.9 s; cpu 14
k= 3: 250 of 250 pairs (88,776 drawn; dist 1:1 2:15 3:234), 534 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.57 (at the caps 1e2/1e3/1e4: 0.57/0.57/0.57) in 3 s
k= 4: 250 of 250 pairs (11,119 drawn; dist 2:4 3:32 4:214), 2,924 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.85 (at the caps 1e2/1e3/1e4: 0.85/0.85/0.85) in 18 s
k= 5: 250 of 250 pairs (3,460 drawn; dist 2:1 3:10 4:63 5:176), 31,412 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.01 (at the caps 1e2/1e3/1e4: 0.99/1.01/1.01) in 119 s
k= 6: 250 of 250 pairs (1,817 drawn; dist 2:1 3:7 4:41 5:79 6:122), 716,769 paths, 3 capped, 0 mismatches, speed-up S/I geo 1.20 (at the caps 1e2/1e3/1e4: 1.05/1.11/1.19) in 1,344 s
k= 7: 250 of 250 pairs (1,438 drawn; dist 3:6 4:34 5:60 6:90 7:60), 4,023,946 paths, 28 capped, 0 mismatches, speed-up S/I geo 1.57 (at the caps 1e2/1e3/1e4: 1.15/1.30/1.51) in 7,410 s
k= 8: 189 of 250 pairs (1,345 drawn; dist 3:6 4:33 5:50 6:86 7:51 8:24), 7,741,793 paths, 63 capped, 0 mismatches, speed-up S/I geo 2.26 (at the caps 1e2/1e3/1e4: 1.43/1.63/2.02) in 14,541 s
k=8: time budget used up after 189 of 250 pairs; the larger k are skipped
CS citeseer: n=384,054 m=1,744,590, loaded in 0.4 s; cpu 0
k= 3: 250 of 250 pairs (1,344,387 drawn; dist 1:18 2:70 3:162), 563 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.49 (at the caps 1e2/1e3/1e4: 0.49/0.49/0.49) in 0 s
k= 4: 250 of 250 pairs (513,630 drawn; dist 1:8 2:27 3:58 4:157), 893 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.62 (at the caps 1e2/1e3/1e4: 0.62/0.62/0.62) in 0 s
k= 5: 250 of 250 pairs (268,138 drawn; dist 1:3 2:11 3:25 4:99 5:112), 2,034 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.89 (at the caps 1e2/1e3/1e4: 0.89/0.89/0.89) in 1 s
k= 6: 250 of 250 pairs (170,924 drawn; dist 1:1 2:6 3:16 4:63 5:71 6:93), 5,413 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.36 (at the caps 1e2/1e3/1e4: 1.34/1.36/1.36) in 3 s
k= 7: 250 of 250 pairs (116,635 drawn; dist 2:2 3:13 4:42 5:49 6:66 7:78), 15,377 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.93 (at the caps 1e2/1e3/1e4: 1.83/1.93/1.93) in 11 s
k= 8: 250 of 250 pairs (83,533 drawn; dist 2:1 3:11 4:29 5:36 6:48 7:58 8:67), 54,845 paths, 0 capped, 0 mismatches, speed-up S/I geo 2.92 (at the caps 1e2/1e3/1e4: 2.56/2.87/2.92) in 40 s
k= 9: 250 of 250 pairs (59,833 drawn; dist 2:1 3:8 4:24 5:23 6:37 7:39 8:45 9:73), 181,269 paths, 0 capped, 0 mismatches, speed-up S/I geo 4.06 (at the caps 1e2/1e3/1e4: 3.17/3.90/4.05) in 145 s
k=10: 250 of 250 pairs (46,652 drawn; dist 2:1 3:7 4:18 5:17 6:30 7:31 8:31 9:60 10:55), 265,577 paths, 1 capped, 0 mismatches, speed-up S/I geo 5.65 (at the caps 1e2/1e3/1e4: 3.91/5.33/5.64) in 315 s
k=11: 250 of 250 pairs (37,031 drawn; dist 2:1 3:4 4:15 5:11 6:26 7:23 8:24 9:54 10:42 11:50), 487,901 paths, 1 capped, 0 mismatches, speed-up S/I geo 8.30 (at the caps 1e2/1e3/1e4: 5.10/7.41/8.27) in 778 s
k=12: 250 of 250 pairs (27,551 drawn; dist 2:1 3:4 4:11 5:7 6:18 7:16 8:19 9:34 10:36 11:45 12:59), 1,027,247 paths, 4 capped, 0 mismatches, speed-up S/I geo 10.20 (at the caps 1e2/1e3/1e4: 5.67/8.83/10.12) in 2,120 s
k=13: 250 of 250 pairs (22,252 drawn; dist 3:4 4:8 5:6 6:14 7:12 8:15 9:30 10:28 11:36 12:50 13:47), 1,578,484 paths, 8 capped, 0 mismatches, speed-up S/I geo 13.83 (at the caps 1e2/1e3/1e4: 6.79/11.12/13.52) in 3,906 s
k=14: 250 of 250 pairs (18,703 drawn; dist 3:1 4:8 5:6 6:12 7:9 8:11 9:25 10:26 11:26 12:42 13:39 14:45), 2,264,625 paths, 14 capped, 0 mismatches, speed-up S/I geo 18.62 (at the caps 1e2/1e3/1e4: 7.58/13.88/17.86) in 6,836 s
k=15: 250 of 250 pairs (15,748 drawn; dist 4:8 5:6 6:10 7:8 8:10 9:22 10:25 11:22 12:35 13:34 14:39 15:31), 3,154,236 paths, 20 capped, 0 mismatches, speed-up S/I geo 26.38 (at the caps 1e2/1e3/1e4: 9.17/18.28/25.57) in 11,571 s
CD com-dblp.ungraph: n=317,080 m=2,099,732, loaded in 0.4 s; cpu 6
k= 3: 250 of 250 pairs (72,516 drawn; dist 1:3 2:22 3:225), 867 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.43 (at the caps 1e2/1e3/1e4: 0.43/0.43/0.43) in 0 s
k= 4: 250 of 250 pairs (8,917 drawn; dist 2:4 3:29 4:217), 2,171 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.65 (at the caps 1e2/1e3/1e4: 0.65/0.65/0.65) in 0 s
k= 5: 250 of 250 pairs (1,587 drawn; dist 3:5 4:46 5:199), 4,901 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.94 (at the caps 1e2/1e3/1e4: 0.93/0.94/0.94) in 4 s
k= 6: 250 of 250 pairs (570 drawn; dist 3:1 4:18 5:69 6:162), 65,193 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.23 (at the caps 1e2/1e3/1e4: 1.11/1.20/1.23) in 27 s
k= 7: 250 of 250 pairs (338 drawn; dist 3:1 4:14 5:41 6:92 7:102), 854,317 paths, 5 capped, 0 mismatches, speed-up S/I geo 1.88 (at the caps 1e2/1e3/1e4: 1.27/1.57/1.82) in 195 s
k= 8: 250 of 250 pairs (278 drawn; dist 3:1 4:12 5:32 6:75 7:86 8:44), 3,942,890 paths, 24 capped, 0 mismatches, speed-up S/I geo 3.77 (at the caps 1e2/1e3/1e4: 1.54/2.21/3.25) in 836 s
k= 9: 250 of 250 pairs (256 drawn; dist 3:1 4:12 5:28 6:70 7:77 8:41 9:21), 11,284,565 paths, 88 capped, 0 mismatches, speed-up S/I geo 7.63 (at the caps 1e2/1e3/1e4: 2.03/2.92/5.30) in 2,425 s
k=10: 250 of 250 pairs (251 drawn; dist 3:1 4:12 5:26 6:70 7:76 8:41 9:19 10:5), 18,657,301 paths, 167 capped, 0 mismatches, speed-up S/I geo 11.01 (at the caps 1e2/1e3/1e4: 2.74/3.63/7.19) in 4,257 s
k=11: 250 of 250 pairs (250 drawn; dist 3:1 4:12 5:26 6:69 7:76 8:41 9:19 10:5 11:1), 22,984,021 paths, 220 capped, 0 mismatches, speed-up S/I geo 12.01 (at the caps 1e2/1e3/1e4: 3.52/4.52/8.17) in 5,676 s
k=12: 250 of 250 pairs (250 drawn; dist 3:1 4:12 5:26 6:69 7:76 8:41 9:19 10:5 11:1), 24,329,510 paths, 242 capped, 0 mismatches, speed-up S/I geo 12.71 (at the caps 1e2/1e3/1e4: 4.40/5.23/8.33) in 5,725 s
k=13: 250 of 250 pairs (250 drawn; dist 3:1 4:12 5:26 6:69 7:76 8:41 9:19 10:5 11:1), 24,838,221 paths, 248 capped, 0 mismatches, speed-up S/I geo 11.92 (at the caps 1e2/1e3/1e4: 5.44/6.22/9.00) in 5,400 s
k=14: 250 of 250 pairs (250 drawn; dist 3:1 4:12 5:26 6:69 7:76 8:41 9:19 10:5 11:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 11.78 (at the caps 1e2/1e3/1e4: 6.32/7.13/9.74) in 5,454 s
k=15: 250 of 250 pairs (250 drawn; dist 3:1 4:12 5:26 6:69 7:76 8:41 9:19 10:5 11:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 12.08 (at the caps 1e2/1e3/1e4: 7.26/8.02/10.63) in 6,093 s
G0 web-Google: n=875,713 m=5,105,039, loaded in 1.4 s; cpu 12
k= 3: 250 of 250 pairs (1,310,496 drawn; dist 1:9 2:48 3:193), 1,559 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.47 (at the caps 1e2/1e3/1e4: 0.47/0.47/0.47) in 0 s
k= 4: 250 of 250 pairs (344,483 drawn; dist 1:2 2:9 3:54 4:185), 5,257 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.59 (at the caps 1e2/1e3/1e4: 0.60/0.59/0.59) in 0 s
k= 5: 250 of 250 pairs (121,088 drawn; dist 1:1 2:2 3:20 4:60 5:167), 34,692 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.75 (at the caps 1e2/1e3/1e4: 0.75/0.75/0.75) in 1 s
k= 6: 250 of 250 pairs (45,618 drawn; dist 2:1 3:7 4:18 5:67 6:157), 33,811 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.05 (at the caps 1e2/1e3/1e4: 1.04/1.05/1.05) in 4 s
k= 7: 250 of 250 pairs (16,419 drawn; dist 2:1 3:6 4:11 5:24 6:51 7:157), 407,592 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.57 (at the caps 1e2/1e3/1e4: 1.46/1.57/1.57) in 29 s
k= 8: 250 of 250 pairs (6,567 drawn; dist 3:3 4:4 5:11 6:20 7:63 8:149), 746,635 paths, 5 capped, 0 mismatches, speed-up S/I geo 2.11 (at the caps 1e2/1e3/1e4: 1.83/2.06/2.11) in 103 s
k= 9: 250 of 250 pairs (3,013 drawn; dist 3:2 4:2 5:6 6:9 7:31 8:59 9:141), 1,095,944 paths, 9 capped, 0 mismatches, speed-up S/I geo 2.70 (at the caps 1e2/1e3/1e4: 2.00/2.52/2.69) in 262 s
k=10: 250 of 250 pairs (1,680 drawn; dist 4:1 5:4 6:6 7:19 8:29 9:73 10:118), 1,665,124 paths, 10 capped, 0 mismatches, speed-up S/I geo 3.79 (at the caps 1e2/1e3/1e4: 2.23/3.14/3.69) in 1,341 s
k=11: 250 of 250 pairs (1,071 drawn; dist 4:1 6:4 7:13 8:20 9:41 10:73 11:98), 2,769,980 paths, 18 capped, 0 mismatches, speed-up S/I geo 5.96 (at the caps 1e2/1e3/1e4: 2.58/4.03/5.52) in 3,060 s
k=12: 250 of 250 pairs (782 drawn; dist 6:3 7:7 8:17 9:27 10:55 11:71 12:70), 4,812,482 paths, 36 capped, 0 mismatches, speed-up S/I geo 9.07 (at the caps 1e2/1e3/1e4: 2.88/5.23/7.79) in 6,752 s
k=13: 250 of 250 pairs (653 drawn; dist 6:2 7:5 8:16 9:21 10:41 11:55 12:58 13:52), 8,037,074 paths, 66 capped, 0 mismatches, speed-up S/I geo 13.78 (at the caps 1e2/1e3/1e4: 3.18/6.31/11.34) in 12,760 s
k=14: 128 of 250 pairs (613 drawn; dist 6:2 7:5 8:15 9:21 10:38 11:53 12:53 13:47 14:16), 6,824,052 paths, 59 capped, 0 mismatches, speed-up S/I geo 27.55 (at the caps 1e2/1e3/1e4: 3.92/8.54/20.59) in 14,416 s
k=14: time budget used up after 128 of 250 pairs; the larger k are skipped
CA com-amazon: n=334,863 m=1,851,744, loaded in 0.3 s; cpu 10
k=3..7: repeated on 2027-01-01, see the end of summary.md
k= 3: 250 of 250 pairs (503,860 drawn; dist 1:6 2:52 3:192), 774 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.49 (at the caps 1e2/1e3/1e4: 0.49/0.49/0.49) in 0 s
k= 4: 250 of 250 pairs (135,360 drawn; dist 1:2 2:23 3:51 4:174), 3,027 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.62 (at the caps 1e2/1e3/1e4: 0.62/0.62/0.62) in 0 s
k= 5: 250 of 250 pairs (40,547 drawn; dist 1:1 2:8 3:13 4:53 5:175), 14,957 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.80 (at the caps 1e2/1e3/1e4: 0.80/0.80/0.80) in 0 s
k= 6: 250 of 250 pairs (13,163 drawn; dist 2:2 3:3 4:13 5:63 6:169), 20,485 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.05 (at the caps 1e2/1e3/1e4: 1.03/1.05/1.05) in 1 s
k= 7: 250 of 250 pairs (5,452 drawn; dist 3:1 4:3 5:18 6:76 7:152), 32,788 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.34 (at the caps 1e2/1e3/1e4: 1.26/1.33/1.34) in 4 s
k= 8: 250 of 250 pairs (2,312 drawn; dist 4:1 5:8 6:37 7:69 8:135), 275,551 paths, 1 capped, 0 mismatches, speed-up S/I geo 1.77 (at the caps 1e2/1e3/1e4: 1.55/1.73/1.77) in 18 s
k= 9: 250 of 250 pairs (1,226 drawn; dist 4:1 5:3 6:22 7:41 8:71 9:112), 675,040 paths, 2 capped, 0 mismatches, speed-up S/I geo 2.78 (at the caps 1e2/1e3/1e4: 1.99/2.49/2.76) in 91 s
k=10: 250 of 250 pairs (746 drawn; dist 5:3 6:12 7:27 8:45 9:66 10:97), 1,951,508 paths, 10 capped, 0 mismatches, speed-up S/I geo 4.53 (at the caps 1e2/1e3/1e4: 2.42/3.54/4.34) in 359 s
k=11: 250 of 250 pairs (506 drawn; dist 5:3 6:9 7:17 8:32 9:40 10:68 11:81), 3,648,695 paths, 25 capped, 0 mismatches, speed-up S/I geo 7.34 (at the caps 1e2/1e3/1e4: 2.89/4.88/6.74) in 1,112 s
k=12: 250 of 250 pairs (413 drawn; dist 5:2 6:8 7:13 8:27 9:32 10:55 11:68 12:45), 6,341,783 paths, 46 capped, 0 mismatches, speed-up S/I geo 12.99 (at the caps 1e2/1e3/1e4: 3.34/6.32/11.06) in 3,337 s
k=13: 250 of 250 pairs (354 drawn; dist 5:2 6:6 7:11 8:22 9:30 10:48 11:58 12:40 13:33), 10,128,205 paths, 81 capped, 0 mismatches, speed-up S/I geo 23.21 (at the caps 1e2/1e3/1e4: 3.95/8.23/17.02) in 8,018 s
k=14: 250 of 250 pairs (306 drawn; dist 5:2 6:5 7:8 8:19 9:24 10:43 11:52 12:36 13:27 14:34), 13,755,963 paths, 121 capped, 0 mismatches, speed-up S/I geo 30.64 (at the caps 1e2/1e3/1e4: 4.66/9.28/20.87) in 14,038 s
k=15: 185 of 250 pairs (281 drawn; dist 5:2 6:5 7:4 8:16 9:23 10:38 11:48 12:35 13:23 14:33 15:23), 11,889,836 paths, 107 capped, 0 mismatches, speed-up S/I geo 40.78 (at the caps 1e2/1e3/1e4: 5.33/11.57/26.43) in 15,363 s
k=15: time budget used up after 185 of 250 pairs; the larger k are skipped
BS web-BerkStan: n=685,230 m=7,600,595, loaded in 0.8 s; cpu 2
k= 3: 250 of 250 pairs (229,318 drawn; dist 1:5 2:44 3:201), 3,001 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.43 (at the caps 1e2/1e3/1e4: 0.44/0.43/0.43) in 1 s
k= 4: 250 of 250 pairs (57,104 drawn; dist 1:1 2:12 3:45 4:192), 140,844 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.53 (at the caps 1e2/1e3/1e4: 0.55/0.53/0.53) in 7 s
k= 5: 250 of 250 pairs (23,595 drawn; dist 2:7 3:19 4:76 5:148), 339,852 paths, 3 capped, 0 mismatches, speed-up S/I geo 0.72 (at the caps 1e2/1e3/1e4: 0.77/0.74/0.73) in 26 s
k= 6: 250 of 250 pairs (11,383 drawn; dist 2:4 3:9 4:33 5:67 6:137), 531,985 paths, 3 capped, 0 mismatches, speed-up S/I geo 0.94 (at the caps 1e2/1e3/1e4: 0.98/0.97/0.95) in 126 s
k= 7: 250 of 250 pairs (6,190 drawn; dist 2:2 3:5 4:18 5:37 6:68 7:120), 1,724,460 paths, 12 capped, 0 mismatches, speed-up S/I geo 1.36 (at the caps 1e2/1e3/1e4: 1.29/1.36/1.35) in 513 s
k= 8: 250 of 250 pairs (3,407 drawn; dist 2:2 3:3 4:11 5:21 6:38 7:68 8:107), 3,118,647 paths, 23 capped, 0 mismatches, speed-up S/I geo 1.94 (at the caps 1e2/1e3/1e4: 1.64/1.92/1.98) in 1,539 s
k= 9: 250 of 250 pairs (2,331 drawn; dist 2:2 4:8 5:15 6:22 7:42 8:72 9:89), 4,753,467 paths, 39 capped, 0 mismatches, speed-up S/I geo 2.78 (at the caps 1e2/1e3/1e4: 1.96/2.56/2.84) in 3,093 s
k=10: 250 of 250 pairs (1,596 drawn; dist 2:1 4:8 5:12 6:17 7:25 8:48 9:64 10:75), 6,679,125 paths, 55 capped, 0 mismatches, speed-up S/I geo 3.98 (at the caps 1e2/1e3/1e4: 2.41/3.38/3.95) in 6,409 s
k=11: 250 of 250 pairs (1,284 drawn; dist 2:1 4:8 5:9 6:15 7:21 8:36 9:50 10:57 11:53), 10,597,611 paths, 89 capped, 0 mismatches, speed-up S/I geo 5.79 (at the caps 1e2/1e3/1e4: 3.20/4.70/5.83) in 13,895 s
k=12: 137 of 250 pairs (1,048 drawn; dist 2:1 4:7 5:8 6:15 7:16 8:30 9:44 10:46 11:39 12:44), 7,438,204 paths, 66 capped, 0 mismatches, speed-up S/I geo 7.23 (at the caps 1e2/1e3/1e4: 3.21/5.26/7.12) in 14,907 s
k=12: time budget used up after 137 of 250 pairs; the larger k are skipped
Ten wiki_talk_en: n=2,863,439 m=8,925,670, loaded in 2.3 s; cpu 0
k= 3: 250 of 250 pairs (8,568 drawn; dist 2:3 3:247), 1,173 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.31 (at the caps 1e2/1e3/1e4: 0.31/0.31/0.31) in 2 s
k= 4: 250 of 250 pairs (2,412 drawn; dist 3:65 4:185), 83,878 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.51 (at the caps 1e2/1e3/1e4: 0.57/0.52/0.51) in 82 s
k= 5: 250 of 250 pairs (2,158 drawn; dist 3:58 4:159 5:33), 6,936,214 paths, 34 capped, 0 mismatches, speed-up S/I geo 0.34 (at the caps 1e2/1e3/1e4: 0.74/0.44/0.34) in 8,159 s
k= 6: 124 of 250 pairs (2,140 drawn; dist 3:58 4:158 5:32 6:2), 11,544,456 paths, 110 capped, 0 mismatches, speed-up S/I geo 0.30 (at the caps 1e2/1e3/1e4: 1.16/0.59/0.32) in 14,623 s
k=6: time budget used up after 124 of 250 pairs; the larger k are skipped
LJ soc-LiveJournal1: n=4,846,609 m=68,475,391, loaded in 15.1 s; cpu 14
k= 3: 250 of 250 pairs (57,664 drawn; dist 2:7 3:243), 1,152 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.43 (at the caps 1e2/1e3/1e4: 0.43/0.43/0.43) in 1 s
k= 4: 250 of 250 pairs (4,922 drawn; dist 2:1 3:19 4:230), 22,478 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.86 (at the caps 1e2/1e3/1e4: 0.87/0.87/0.86) in 16 s
k= 5: 250 of 250 pairs (1,052 drawn; dist 3:3 4:41 5:206), 43,790 paths, 0 capped, 0 mismatches, speed-up S/I geo 1.03 (at the caps 1e2/1e3/1e4: 0.98/1.02/1.03) in 168 s
k= 6: 250 of 250 pairs (471 drawn; dist 4:18 5:86 6:146), 1,196,678 paths, 7 capped, 0 mismatches, speed-up S/I geo 1.37 (at the caps 1e2/1e3/1e4: 0.98/1.09/1.29) in 2,159 s
k= 7: 250 of 250 pairs (354 drawn; dist 4:12 5:59 6:116 7:63), 5,044,225 paths, 37 capped, 0 mismatches, speed-up S/I geo 2.43 (at the caps 1e2/1e3/1e4: 1.03/1.31/1.87) in 11,527 s
k= 8: 114 of 250 pairs (337 drawn; dist 4:12 5:56 6:109 7:60 8:13), 6,854,810 paths, 55 capped, 0 mismatches, speed-up S/I geo 5.92 (at the caps 1e2/1e3/1e4: 1.34/1.57/2.66) in 14,471 s
k=8: time budget used up after 114 of 250 pairs; the larger k are skipped
WT trec-wt10g: n=1,601,787 m=8,063,026, loaded in 1.2 s; cpu 8
k= 3: 250 of 250 pairs (978,276 drawn; dist 1:1 2:42 3:207), 1,022 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.24 (at the caps 1e2/1e3/1e4: 0.24/0.24/0.24) in 0 s
k= 4: 250 of 250 pairs (372,333 drawn; dist 2:17 3:79 4:154), 45,429 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.45 (at the caps 1e2/1e3/1e4: 0.45/0.45/0.45) in 6 s
k= 5: 250 of 250 pairs (193,830 drawn; dist 2:8 3:47 4:92 5:103), 65,630 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.72 (at the caps 1e2/1e3/1e4: 0.74/0.72/0.72) in 23 s
k= 6: 250 of 250 pairs (88,411 drawn; dist 2:3 3:20 4:43 5:64 6:120), 288,480 paths, 1 capped, 0 mismatches, speed-up S/I geo 0.94 (at the caps 1e2/1e3/1e4: 0.98/0.95/0.94) in 123 s
k= 7: 250 of 250 pairs (49,456 drawn; dist 3:11 4:24 5:32 6:72 7:111), 1,323,472 paths, 7 capped, 0 mismatches, speed-up S/I geo 1.39 (at the caps 1e2/1e3/1e4: 1.43/1.39/1.38) in 504 s
k= 8: 250 of 250 pairs (29,953 drawn; dist 3:9 4:14 5:20 6:49 7:66 8:92), 2,465,281 paths, 21 capped, 0 mismatches, speed-up S/I geo 1.77 (at the caps 1e2/1e3/1e4: 1.75/1.77/1.77) in 1,266 s
k= 9: 250 of 250 pairs (19,313 drawn; dist 3:7 4:13 5:11 6:29 7:44 8:61 9:85), 3,313,840 paths, 23 capped, 0 mismatches, speed-up S/I geo 2.02 (at the caps 1e2/1e3/1e4: 1.96/2.00/2.00) in 4,433 s
k=10: 250 of 250 pairs (11,833 drawn; dist 3:4 4:10 5:7 6:17 7:26 8:42 9:56 10:88), 4,235,928 paths, 34 capped, 0 mismatches, speed-up S/I geo 2.39 (at the caps 1e2/1e3/1e4: 2.32/2.49/2.38) in 4,510 s
k=11: 250 of 250 pairs (7,928 drawn; dist 3:3 4:8 5:6 6:14 7:22 8:30 9:33 10:70 11:64), 5,899,359 paths, 50 capped, 0 mismatches, speed-up S/I geo 2.86 (at the caps 1e2/1e3/1e4: 2.60/2.97/2.93) in 7,167 s
k=12: 250 of 250 pairs (5,878 drawn; dist 3:2 4:8 5:4 6:9 7:18 8:23 9:21 10:54 11:49 12:62), 6,629,538 paths, 57 capped, 0 mismatches, speed-up S/I geo 3.44 (at the caps 1e2/1e3/1e4: 2.82/3.48/3.43) in 12,025 s
k=13: 250 of 250 pairs (4,475 drawn; dist 3:1 4:5 5:3 6:8 7:17 8:19 9:15 10:39 11:38 12:46 13:59), 8,069,528 paths, 70 capped, 0 mismatches, speed-up S/I geo 4.27 (at the caps 1e2/1e3/1e4: 3.16/4.09/4.44) in 10,536 s
k=14: 229 of 250 pairs (3,497 drawn; dist 4:5 5:2 6:7 7:13 8:11 9:11 10:27 11:32 12:38 13:49 14:55), 7,960,624 paths, 65 capped, 0 mismatches, speed-up S/I geo 5.94 (at the caps 1e2/1e3/1e4: 3.47/4.83/5.61) in 14,527 s
k=14: time budget used up after 229 of 250 pairs; the larger k are skipped
Wes wikipedia_link_es: n=3,033,373 m=46,652,467, loaded in 10.5 s; cpu 6
k= 3: 250 of 250 pairs (8,418 drawn; dist 2:6 3:244), 2,499 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.49 (at the caps 1e2/1e3/1e4: 0.49/0.49/0.49) in 7 s
k= 4: 250 of 250 pairs (1,490 drawn; dist 3:40 4:210), 39,974 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.70 (at the caps 1e2/1e3/1e4: 0.74/0.70/0.70) in 124 s
k= 5: 250 of 250 pairs (646 drawn; dist 3:16 4:81 5:153), 1,029,294 paths, 4 capped, 0 mismatches, speed-up S/I geo 0.63 (at the caps 1e2/1e3/1e4: 0.80/0.71/0.64) in 1,860 s
k= 6: 250 of 250 pairs (467 drawn; dist 3:10 4:59 5:111 6:70), 6,441,834 paths, 52 capped, 0 mismatches, speed-up S/I geo 0.54 (at the caps 1e2/1e3/1e4: 0.89/0.81/0.64) in 11,010 s
k= 7: 194 of 250 pairs (434 drawn; dist 3:9 4:54 5:106 6:67 7:14), 13,787,233 paths, 123 capped, 0 mismatches, speed-up S/I geo 0.41 (at the caps 1e2/1e3/1e4: 1.24/1.12/0.70) in 14,583 s
k=7: time budget used up after 194 of 250 pairs; the larger k are skipped
ID dimacs10-in-2004: n=1,382,867 m=27,182,946, loaded in 2.7 s; cpu 10
k= 3: 250 of 250 pairs (57,058 drawn; dist 2:118 3:132), 66,845 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.39 (at the caps 1e2/1e3/1e4: 0.40/0.39/0.39) in 19 s
k= 4: 250 of 250 pairs (11,303 drawn; dist 2:19 3:27 4:204), 1,244,177 paths, 9 capped, 0 mismatches, speed-up S/I geo 0.71 (at the caps 1e2/1e3/1e4: 0.74/0.72/0.71) in 855 s
k= 5: 250 of 250 pairs (3,687 drawn; dist 2:6 3:7 4:61 5:176), 1,112,297 paths, 9 capped, 0 mismatches, speed-up S/I geo 1.17 (at the caps 1e2/1e3/1e4: 1.18/1.18/1.17) in 489 s
k= 6: 250 of 250 pairs (1,480 drawn; dist 2:3 3:2 4:19 5:78 6:148), 1,967,620 paths, 15 capped, 0 mismatches, speed-up S/I geo 1.54 (at the caps 1e2/1e3/1e4: 1.35/1.49/1.53) in 1,627 s
k= 7: 250 of 250 pairs (808 drawn; dist 2:1 3:1 4:6 5:40 6:79 7:123), 4,288,738 paths, 33 capped, 0 mismatches, speed-up S/I geo 2.19 (at the caps 1e2/1e3/1e4: 1.47/1.83/2.05) in 11,586 s
k= 8: 186 of 250 pairs (508 drawn; dist 2:1 3:1 4:4 5:25 6:54 7:83 8:82), 6,421,808 paths, 54 capped, 0 mismatches, speed-up S/I geo 2.48 (at the caps 1e2/1e3/1e4: 1.64/2.02/2.29) in 14,460 s
k=8: time budget used up after 186 of 250 pairs; the larger k are skipped
Scd petster-carnivore: n=623,748 m=31,390,332, loaded in 3.8 s; cpu 0
k= 3: 250 of 250 pairs (776 drawn; dist 2:35 3:215), 66,175 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.41 (at the caps 1e2/1e3/1e4: 0.42/0.41/0.41) in 168 s
k= 4: 250 of 250 pairs (450 drawn; dist 2:24 3:125 4:101), 5,689,681 paths, 38 capped, 0 mismatches, speed-up S/I geo 0.42 (at the caps 1e2/1e3/1e4: 0.74/0.53/0.43) in 8,223 s
k= 5: 233 of 250 pairs (300 drawn; dist 2:20 3:82 4:67 5:81), 14,163,418 paths, 127 capped, 0 mismatches, speed-up S/I geo 0.64 (at the caps 1e2/1e3/1e4: 1.15/1.04/0.75) in 14,448 s
k=5: time budget used up after 233 of 250 pairs; the larger k are skipped
CY com-youtube: n=1,134,890 m=5,975,248, loaded in 1.6 s; cpu 4
k= 3: 250 of 250 pairs (6,274 drawn; dist 2:12 3:238), 983 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.42 (at the caps 1e2/1e3/1e4: 0.42/0.42/0.42) in 2 s
k= 4: 250 of 250 pairs (869 drawn; dist 2:3 3:31 4:216), 28,565 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.67 (at the caps 1e2/1e3/1e4: 0.69/0.67/0.67) in 28 s
k= 5: 250 of 250 pairs (406 drawn; dist 2:2 3:15 4:102 5:131), 1,196,909 paths, 6 capped, 0 mismatches, speed-up S/I geo 0.74 (at the caps 1e2/1e3/1e4: 0.83/0.77/0.73) in 886 s
k= 6: 250 of 250 pairs (295 drawn; dist 3:11 4:72 5:94 6:73), 6,263,852 paths, 43 capped, 0 mismatches, speed-up S/I geo 0.72 (at the caps 1e2/1e3/1e4: 0.98/0.86/0.73) in 3,418 s
k= 7: 250 of 250 pairs (262 drawn; dist 3:11 4:66 5:84 6:60 7:29), 15,676,358 paths, 144 capped, 0 mismatches, speed-up S/I geo 0.64 (at the caps 1e2/1e3/1e4: 1.34/1.14/0.76) in 7,514 s
k= 8: 250 of 250 pairs (256 drawn; dist 3:11 4:64 5:81 6:59 7:29 8:6), 20,973,595 paths, 200 capped, 0 mismatches, speed-up S/I geo 0.58 (at the caps 1e2/1e3/1e4: 1.88/1.56/0.85) in 9,782 s
k= 9: 250 of 250 pairs (251 drawn; dist 3:11 4:63 5:78 6:58 7:29 8:6 9:5), 23,697,468 paths, 235 capped, 0 mismatches, speed-up S/I geo 0.57 (at the caps 1e2/1e3/1e4: 2.55/2.12/1.03) in 10,787 s
k=10: 250 of 250 pairs (250 drawn; dist 3:11 4:63 5:78 6:58 7:28 8:6 9:5 10:1), 24,285,632 paths, 241 capped, 0 mismatches, speed-up S/I geo 0.59 (at the caps 1e2/1e3/1e4: 3.31/2.69/1.20) in 10,726 s
k=11: 250 of 250 pairs (250 drawn; dist 3:11 4:63 5:78 6:58 7:28 8:6 9:5 10:1), 24,872,789 paths, 248 capped, 0 mismatches, speed-up S/I geo 0.61 (at the caps 1e2/1e3/1e4: 4.11/3.30/1.39) in 10,772 s
k=12: 250 of 250 pairs (250 drawn; dist 3:11 4:63 5:78 6:58 7:28 8:6 9:5 10:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 0.64 (at the caps 1e2/1e3/1e4: 4.94/3.90/1.57) in 10,372 s
k=13: 250 of 250 pairs (250 drawn; dist 3:11 4:63 5:78 6:58 7:28 8:6 9:5 10:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 0.67 (at the caps 1e2/1e3/1e4: 5.75/4.49/1.75) in 10,467 s
k=14: 250 of 250 pairs (250 drawn; dist 3:11 4:63 5:78 6:58 7:28 8:6 9:5 10:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 0.72 (at the caps 1e2/1e3/1e4: 6.47/5.10/2.02) in 10,684 s
k=15: 250 of 250 pairs (250 drawn; dist 3:11 4:63 5:78 6:58 7:28 8:6 9:5 10:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 0.77 (at the caps 1e2/1e3/1e4: 7.31/5.78/2.27) in 10,543 s
FL flickr-growth: n=2,302,925 m=33,140,017, loaded in 5.4 s; cpu 12
k= 3: 250 of 250 pairs (10,737 drawn; dist 2:15 3:235), 38,542 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.44 (at the caps 1e2/1e3/1e4: 0.45/0.44/0.44) in 9 s
k= 4: 250 of 250 pairs (2,040 drawn; dist 2:4 3:34 4:212), 747,347 paths, 3 capped, 0 mismatches, speed-up S/I geo 0.67 (at the caps 1e2/1e3/1e4: 0.72/0.69/0.67) in 316 s
k= 5: 250 of 250 pairs (920 drawn; dist 2:1 3:15 4:87 5:147), 3,032,242 paths, 22 capped, 0 mismatches, speed-up S/I geo 0.65 (at the caps 1e2/1e3/1e4: 0.78/0.74/0.68) in 1,571 s
k= 6: 250 of 250 pairs (574 drawn; dist 3:11 4:63 5:91 6:85), 8,755,372 paths, 71 capped, 0 mismatches, speed-up S/I geo 0.63 (at the caps 1e2/1e3/1e4: 0.96/0.91/0.75) in 4,283 s
k= 7: 250 of 250 pairs (483 drawn; dist 3:8 4:52 5:74 6:71 7:45), 15,208,241 paths, 141 capped, 0 mismatches, speed-up S/I geo 0.63 (at the caps 1e2/1e3/1e4: 1.36/1.30/0.97) in 7,544 s
k= 8: 250 of 250 pairs (433 drawn; dist 3:7 4:47 5:69 6:66 7:40 8:21), 19,906,861 paths, 192 capped, 0 mismatches, speed-up S/I geo 0.64 (at the caps 1e2/1e3/1e4: 1.95/1.83/1.26) in 9,979 s
k= 9: 250 of 250 pairs (418 drawn; dist 3:7 4:46 5:68 6:61 7:40 8:19 9:9), 22,728,416 paths, 224 capped, 0 mismatches, speed-up S/I geo 0.66 (at the caps 1e2/1e3/1e4: 2.66/2.49/1.59) in 10,404 s
k=10: 250 of 250 pairs (414 drawn; dist 3:7 4:46 5:67 6:60 7:40 8:19 9:9 10:2), 24,093,880 paths, 240 capped, 0 mismatches, speed-up S/I geo 0.72 (at the caps 1e2/1e3/1e4: 3.52/3.28/2.01) in 10,554 s
k=11: 250 of 250 pairs (413 drawn; dist 3:7 4:46 5:67 6:59 7:40 8:19 9:9 10:2 11:1), 24,711,812 paths, 247 capped, 0 mismatches, speed-up S/I geo 0.79 (at the caps 1e2/1e3/1e4: 4.34/4.03/2.40) in 10,990 s
k=12: 250 of 250 pairs (413 drawn; dist 3:7 4:46 5:67 6:59 7:40 8:19 9:9 10:2 11:1), 24,925,231 paths, 249 capped, 0 mismatches, speed-up S/I geo 0.85 (at the caps 1e2/1e3/1e4: 5.11/4.75/2.80) in 11,747 s
k=13: 250 of 250 pairs (413 drawn; dist 3:7 4:46 5:67 6:59 7:40 8:19 9:9 10:2 11:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 0.94 (at the caps 1e2/1e3/1e4: 5.97/5.52/3.23) in 12,051 s
k=14: 250 of 250 pairs (413 drawn; dist 3:7 4:46 5:67 6:59 7:40 8:19 9:9 10:2 11:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.02 (at the caps 1e2/1e3/1e4: 6.84/6.33/3.66) in 12,278 s
k=15: 250 of 250 pairs (413 drawn; dist 3:7 4:46 5:67 6:59 7:40 8:19 9:9 10:2 11:1), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.11 (at the caps 1e2/1e3/1e4: 7.70/7.13/4.12) in 12,714 s
SK as-skitter: n=1,696,415 m=22,190,596, loaded in 3.6 s; cpu 2
k= 3: 250 of 250 pairs (5,633 drawn; dist 2:17 3:233), 3,711 paths, 0 capped, 0 mismatches, speed-up S/I geo 0.51 (at the caps 1e2/1e3/1e4: 0.51/0.51/0.51) in 6 s
k= 4: 250 of 250 pairs (835 drawn; dist 2:3 3:28 4:219), 226,344 paths, 1 capped, 0 mismatches, speed-up S/I geo 0.74 (at the caps 1e2/1e3/1e4: 0.78/0.75/0.74) in 338 s
k= 5: 250 of 250 pairs (357 drawn; dist 2:2 3:12 4:94 5:142), 2,314,165 paths, 15 capped, 0 mismatches, speed-up S/I geo 0.90 (at the caps 1e2/1e3/1e4: 0.91/0.89/0.88) in 2,094 s
k= 6: 250 of 250 pairs (268 drawn; dist 2:1 3:9 4:69 5:106 6:65), 8,374,141 paths, 62 capped, 0 mismatches, speed-up S/I geo 1.04 (at the caps 1e2/1e3/1e4: 1.01/1.01/0.97) in 6,497 s
k= 7: 250 of 250 pairs (254 drawn; dist 2:1 3:8 4:64 5:101 6:63 7:13), 18,757,260 paths, 169 capped, 0 mismatches, speed-up S/I geo 0.99 (at the caps 1e2/1e3/1e4: 1.35/1.30/1.09) in 10,339 s
k= 8: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 23,704,802 paths, 234 capped, 0 mismatches, speed-up S/I geo 0.94 (at the caps 1e2/1e3/1e4: 2.00/1.88/1.37) in 12,214 s
k= 9: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 24,814,059 paths, 247 capped, 0 mismatches, speed-up S/I geo 1.05 (at the caps 1e2/1e3/1e4: 2.84/2.66/1.83) in 12,385 s
k=10: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 24,979,224 paths, 249 capped, 0 mismatches, speed-up S/I geo 1.20 (at the caps 1e2/1e3/1e4: 3.65/3.38/2.35) in 13,215 s
k=11: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.32 (at the caps 1e2/1e3/1e4: 4.44/4.10/2.78) in 13,608 s
k=12: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.44 (at the caps 1e2/1e3/1e4: 5.29/4.86/3.12) in 13,771 s
k=13: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.44 (at the caps 1e2/1e3/1e4: 6.04/5.46/3.40) in 13,607 s
k=14: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.36 (at the caps 1e2/1e3/1e4: 6.87/6.14/3.56) in 13,158 s
k=15: 250 of 250 pairs (251 drawn; dist 2:1 3:8 4:64 5:100 6:61 7:13 8:3), 25,000,000 paths, 250 capped, 0 mismatches, speed-up S/I geo 1.42 (at the caps 1e2/1e3/1e4: 7.71/6.89/3.89) in 13,577 s
```

Finished 2027-01-01 17:05:26, after 46:33:59.

## CA, k = 3 to 7: repeated

For CA and k = 3 to 7, the lines above and the rows of CA.csv come from a repetition on 2027-01-01 (18:31:26 to 18:31:40) with the same code, the
same pairs and the same core, again beside seven other networks. In the first run, CA was disturbed in its first seconds, for an unknown reason: at
k = 6, the 10% and 90% quantiles of the speed-up were 0.40 and 5.52, against 0.70 and 1.73 now. The geometric means of the speed-up for k = 3 to 7
were 0.48, 0.63, 0.77, 1.19 and 1.36. Paths and capped runs are the same. No other network was disturbed like this.
The rows of the first run are in the git history of CA.csv.
