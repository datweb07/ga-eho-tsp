


## BỘ GIÁO DỤC VÀ ĐÀO TẠO
## ĐẠI HỌC KINH TẾ TP HỒ CHÍ MINH (UEH)
## TRƯỜNG CÔNG NGHỆ VÀ THIẾT KẾ





## ĐỒ ÁN MÔN HỌC

## ĐỀ TÀI
Ứng dụng Thuật toán Genetic Algorithm và
Elephant Herding Optimization cho Bài toán
Người Du Lịch (Traveling Salesman Problem
## - TSP)

## Học Phần: Trí Tuệ Nhân Tạo
## Danh Sách Nhóm:
## 1. TRƯƠNG THÀNH ĐẠT
## 2. NGUYỄN TẤN KHIÊM
## 3. NGUYỄN PHƯƠNG CHINH
## 4. LẠI THÀNH ĐẠT

Chuyên Ngành:  CÔNG NGHỆ THÔNG TIN
## Khóa: K50


Giảng Viên: TS. Đặng Ngọc Hoàng Thành

## 1


## MỤC LỤC
MỤC LỤC...............................................................................................................................................2

DANH SÁCH HÌNH ẢNH....................................................................................................................3
DANH MỤC BẢNG BIỂU....................................................................................................................4
CHƯƠNG 1. TỔNG QUAN..................................................................................................................6
1.1. Giới thiệu bài toán người du lịch................................................................................................6
1.2. Phát biểu bài toán.......................................................................................................................7
1.3. Độ phức tạp và lý do sử dụng thuật toán tìm kiếm.....................................................................8
1.4. Hướng tiếp cận giải quyết...........................................................................................................8
CHƯƠNG 2. GIẢI THUẬT DI TRUYỀN.........................................................................................10
2.1. Giới thiệu về Genetic Algorithm..............................................................................................10
2.2. Cách áp dụng GA cho bài toán TSP.........................................................................................11
2.2.1. Luồng xử lý tổng quát.....................................................................................................11
2.2.2. Khởi tạo quần thể và seed...............................................................................................12
a) Random initialization (mặc định)...................................................................................12
b) Nearest-neighbor initialization (tùy chọn).....................................................................13
c) Mixed initialization (tùy chọn).......................................................................................13
2.2.3. Chọn cha mẹ....................................................................................................................14
a) Tournament Selection (mặc định)..................................................................................14
b) Rank Selection (tùy chọn)..............................................................................................14
c) Roulette Wheel Selection (tùy chọn)..............................................................................15
2.2.4. Lai ghép permutation......................................................................................................15
a) Order Crossover - OX (mặc định)..................................................................................15
b) Partially Mapped Crossover - PMX (tùy chọn).............................................................17
2.2.5. Đột biến...........................................................................................................................18
a) Inversion Mutation (mặc định).......................................................................................19
b) Swap Mutation (tùy chọn)..............................................................................................19
c) Insertion Mutation (tùy chọn).........................................................................................19
d) Scramble Mutation (tùy chọn).......................................................................................19
2.2.6. Elitism và global best......................................................................................................20
2.2.7. Điều kiện dừng và lịch sử...............................................................................................21
2.2.8. Các phương án nâng cao.................................................................................................22
a) Stagnation Stopping.......................................................................................................22
b) Adaptive Mutation.........................................................................................................22
c) Bounded 2-opt Local Search..........................................................................................23
2.2.9. Tổ chức mã nguồn...........................................................................................................25
CHƯƠNG 3. THUẬT TOÁN ELEPHANT HERDING OPTIMIZATION...................................26
3.1. Tổng quan về Elephant Herding Optimization.........................................................................26
3.1.1. Khái niệm EHO...............................................................................................................26
3.1.2. Nguyên lý hành vi đàn voi..............................................................................................26
3.1.3. Các thành phần chính của EHO......................................................................................26
3.2. Áp dụng EHO cho bài toán TSP...............................................................................................28
3.2.1. Mã hóa Random-Key và hàm mục tiêu..........................................................................28
## 2


3.2.2. Phân chia quần thể thành các Clan..................................................................................29
3.2.3. Cập nhật Matriarch..........................................................................................................30
3.2.4. Di chuyển voi thường (Clan Updating Operator)...........................................................31
3.2.5. Tách đàn (Separating Operator)......................................................................................32
3.2.6. Lưu nghiệm tốt nhất (pbest)............................................................................................33
3.3. Quy trình hoạt động của EHO..................................................................................................34
3.3.1. Sơ đồ luồng thuật toán....................................................................................................34
3.3.2. Giả mã (Pseudocode)......................................................................................................34
3.3.3. Giải thích quá trình cập nhật một thế hệ.........................................................................35
3.4. Triển khai thuật toán trong chương trình..................................................................................36
3.4.1. Cấu trúc các module........................................................................................................36
3.4.2. Các tham số cấu hình......................................................................................................37
3.4.3. Điều kiện dừng và quản lý đánh giá...............................................................................38
3.4.4. Độ phức tạp tính toán......................................................................................................39
3.5. Nhận xét và giới hạn của EHO.................................................................................................39
3.5.1. Ưu điểm...........................................................................................................................39
3.5.2. Hạn chế...........................................................................................................................40
3.5.3. Khả năng áp dụng cho TSP.............................................................................................40
3.6. Biến thể rời rạc D-EHO (phương án đối chứng)......................................................................40
CHƯƠNG 4. CÁC KẾT QUẢ THỰC NGHIỆM.............................................................................42
4.1. Thiết kế thực nghiệm và bộ dữ liệu..........................................................................................42
4.2. So sánh các phép toán selection, crossover và mutation của GA.............................................43
4.3. Ổn định của GA theo kích thước TSP......................................................................................46
4.4. Các thử nghiệm cải tiến GA.....................................................................................................49
4.4.1.Khởi tạo Nearest Neighbor (bộ 26 thành phố).................................................................49
4.4.2. Chọn lọc Tournament (bộ 42 thành phố)........................................................................50
4.4.3. Đột biến cố định và đột biến thích nghi - Adaptive mutation (bộ 48 thành phố)...........50
4.4.4. Bật tìm kiếm cục bộ 2-opt (bộ 48 thành phố).................................................................51
4.4.5. Cấu hình kết hợp Best (All) (bộ 48 thành phố)...............................................................51
4.5. Độ nhạy tham số EHO..............................................................................................................52
4.6. So sánh GA và EHO.................................................................................................................54
CHƯƠNG 5. KẾT LUẬN....................................................................................................................58
5.1. Các kết quả đạt được................................................................................................................58
5.1.1.  Cài đặt thuật toán Genetic Algorithm (GA)...................................................................58
5.1.2. Cài đặt thuật toán Elephant Herding Optimization (EHO).............................................58
5.1.3. Xây dựng giao diện đồ họa (GUI) và công cụ thực nghiệm...........................................58
5.2. Những hạn chế và hướng phát triển..........................................................................................61
5.2.1. Những hạn chế................................................................................................................61
5.2.2. Hướng phát triển.............................................................................................................62
TÀI LIỆU THAM KHẢO...................................................................................................................64
PHỤ LỤC..............................................................................................................................................66
## 3


## DANH SÁCH HÌNH ẢNH
Hình 1.1. Ví dụ bài toán TSP với 5 thành phố...........................................................................7

Hình 2.1. Sơ đồ tổng quát của Genetic Algorithm...................................................................11

Hình 2.2. Sơ đồ kiến trúc module và luồng dữ liệu GA...........................................................13

Hình 2.3. Sơ đồ ba phương thức khởi tạo quần thể..................................................................15

Hình 2.4. Sơ đồ ba phương pháp Selection..............................................................................16

Hình 2.5 - Minh họa toán tử Order Crossover (OX)................................................................18

Hình 2.6 - Minh họa toán tử Inversion Mutation.....................................................................20

Hình 2.7. Sơ đồ so sánh bốn phương pháp đột biến.................................................................21

Hình 2.8. Sơ đồ điều kiện dừng GA.........................................................................................23

Hình 3.1. Sơ đồ thao tác chính trên một Clan (Random-Key).................................................31

Hình 3.2. Luồng giải mã Random-Key và tính tâm Clan bằng trung bình cộng.....................32

Hình 3.3. Sơ đồ quy trình cập nhật voi thường (Clan Updating Operator theo phương trình
3.1)............................................................................................................................................33

Hình 3.4. Sơ đồ quy trình Separating Operator theo phương trình (3.4).................................34

Hình 3.5. Sơ đồ cơ chế lưu nghiệm tốt nhất toàn cục (pbest)..................................................35

Hình 3.6. Sơ đồ luồng thuật toán EHO....................................................................................35

Hình 3.7. Sơ đồ kết nối các thành phần chương trình EHO.....................................................38

Hình 3.8. Sơ đồ quy trình kiểm tra điều kiện dừng EHO.........................................................39

Hình 4.1. Đường hội tụ cấu hình mặc định (baseline).............................................................46

Hình 4.2. Biểu đồ so sánh các phương pháp Selection............................................................46

Hình 4.3. Biểu đồ so sánh các phương pháp Mutation............................................................47

Hình 4.4. Tổng hợp biểu đồ phân phối kết quả và mức chênh lệch từng bộ dữ liệu...............50

Hình 4.5. Biểu đồ tổng quan xu hướng....................................................................................50

Hình 4.6. Khởi tạo Nearest Neighbor (26 thành phố)..............................................................53

Hình 4.7. So sánh Adaptive mutation (48 thành phố)..............................................................53

Hình 4.8. So sánh bật 2-opt (48 thành phố).............................................................................53

Hình 4.9. Biểu đồ hội tụ tổng hợp Best (All) (48 thành phố)..................................................53

Hình 4.10. Biểu đồ thử nghiệm tham số Alpha (15 thành phố)...............................................55

Hình 4.11. Biểu đồ thử nghiệm tham số Beta (15 thành phố)..................................................55

Hình 4.12. Biểu đồ thử nghiệm Số clan (26 thành phố)...........................................................55

Hình 4.13. Biểu đồ thử nghiệm Separation count (26 thành phố)............................................55

Hình 4.14. Biểu đồ đường hội tụ EHO (Random-Key), D-EHO và GA (bộ 48 thành phố, seed
11).............................................................................................................................................58

Hình 5.1. Giao diện chính của ứng dụng..................................................................................60

Hình 5.2. Kết quả tìm tuyến đường của thuật toán Genetic Algorithm (GA)..........................61

Hình 5.3. Đồ thị hội tụ của thuật toán Genetic Algorithm (GA) trên bộ dữ liệu.....................61

Hình 5.4. Kết quả chạy thuật toán Elephant Herding Optimization (EHO) trên bộ dữ liệu....62

Hình 5.5. Đồ thị hội tụ của thuật toán Elephant Herding Optimization (EHO) trên bộ dữ liệu..
..................................................................................................................................................62

## 4


## DANH MỤC BẢNG BIỂU
Bảng 2.1. Điều kiện dừng và mã lý do dừng của thuật toán GA.............................................21
Bảng 3.1. Thành phần EHO và cách áp dụng cho bài toán TSP..............................................29
Bảng 3.2. Cấu trúc các module trong chương trình.................................................................37
Bảng 3.3. Các tham số trong EHOConfig................................................................................37
Bảng 3.4. Độ phức tạp tính toán của 3 thuật toán....................................................................39
Bảng 3.5. Bảng so sánh Biến thể rời rạc D-EHO với EHO random-key.................................40
Bảng 4.1. Bộ dữ liệu sử dụng trong thực nghiệm TSP.............................................................42
Bảng 4.2. Cấu hình và số lượt chạy của các nhóm thí nghiệm................................................42
Bảng 4.3. Kết quả so sánh các phép toán Selection, Crossover và Mutation của GA.............44
Bảng 4.4. Đánh giá độ ổn định của GA theo kích thước bài toán TSP....................................46
Bảng 4.5. Kết quả thử nghiệm phương pháp khởi tạo Nearest Neighbor................................49
Bảng 4.6. Kết quả thử nghiệm phương pháp chọn lọc Tournament.........................................50
Bảng 4.7. Kết quả so sánh đột biến cố định và Adaptive Mutation.........................................50
Bảng 4.8. Kết quả thử nghiệm bật/tắt tìm kiếm cục bộ 2-opt..................................................51
Bảng 4.9. Tổng hợp kết quả cấu hình kết hợp Best (All).........................................................51
Bảng 4.10. Kết quả độ nhạy tham số EHO: Alpha, Beta, số clan và Separation Count..........52
Bảng 4.11. So sánh hiệu năng thuật toán EHO và GA.............................................................55
Bảng 4.12. Đối chiếu EHO (Random-Key), D-EHO và GA: quãng đường trung bình và thời
gian chạy trung bình mỗi lượt (giây)........................................................................................56
Bảng 4.13. Thí nghiệm bổ sung: Ảnh hưởng của kích thước bài toán n (6.000 lần đánh giá, 3
seed 11, 23, 37).........................................................................................................................56

## 5


## CHƯƠNG 1. TỔNG QUAN
1.1. Giới thiệu bài toán người du lịch
Bài toán người du lịch (Traveling Salesman Problem - TSP) là một trong những bài
toán tối ưu tổ hợp được nghiên cứu nhiều nhất trong khoa học máy tính và toán học
rời rạc. Bài toán mô tả tình huống một người cần đi thăm một tập thành phố, mỗi
thành phố được thăm đúng một lần, bắt đầu và kết thúc tại cùng một điểm xuất phát.
Mục tiêu là xác định thứ tự thăm sao cho tổng chi phí di chuyển của toàn bộ chuyến
đi là nhỏ nhất.
TSP có ứng dụng thực tiễn rộng rãi: lập lịch phân phối hàng hóa, định tuyến mạch
in điện tử (PCB drilling), lập kế hoạch sản xuất, định tuyến robot công nghiệp và
nhiều bài toán quy hoạch khác, trong đó mục tiêu là tìm chu trình ngắn nhất qua
một tập điểm cho trước.
Trong đồ án này, chi phí di chuyển giữa các thành phố được biểu diễn bằng ma trận
khoảng cách đối xứng. Phần tử tại hàng i, cột j của ma trận chứa chi phí đi từ thành
phố i đến thành phố j. Vì tính đối xứng, chi phí đi từ i đến j bằng chi phí đi từ j về i,
tức là chúng ta đang giải Symmetric TSP.

Hình 1.1. Ví dụ bài toán TSP với 5 thành phố
Hình 1.1 minh họa một bài TSP nhỏ với 5 thành phố. Mỗi nút tròn biểu diễn một
thành phố, các mũi tên thể hiện hành trình được chọn với khoảng cách tương ứng
## 6

## Python

ghi trên mỗi cạnh. Mục tiêu là tìm chu trình đi qua tất cả 5 thành phố với tổng
khoảng cách nhỏ nhất.
1.2. Phát biểu bài toán
Đầu vào: Tập thành phố  và ma trận khoảng cách  kích thước
## 푉=0,1,...,푛−1퐷
, trong đó  là chi phí đi từ thành phố  đến thành phố .
## 푛×푛퐷
## 푖푗
## 푖푗
Điều kiện: Ma trận  phải thỏa mãn:
## 퐷
## ●
Vuông: kích thước  với
## 푛×푛푛≥3
## ●
Đường chéo bằng 0:
## 퐷
## 푖푖
## =0
## ●
Đối xứng:
## 퐷
## 푖푗
## =퐷
## 푗푖
● Các phần tử hữu hạn và không âm
Biểu diễn nghiệm: Một hành trình hợp lệ là hoán vị  của tất cả thành phố, với quy
π
ước  (cố định thành phố 0 làm điểm xuất phát). Trong hệ thống, route
π[0]=0
được lưu dưới dạng tuple số nguyên 0-based, ví dụ (0, 3, 2, 1) cho bài toán 4 thành
phố.
Hàm mục tiêu: Chi phí của hành trình  được tính là:
π

## 퐿(π)=
## 푘=0
## 푛−2
## ∑퐷[π[푘],π[푘+1]]+퐷[π[푛−1],π[0]]
Trong đó số hạng cuối  là chi phí quay trở về thành phố xuất
## 퐷[π[푛−1],π[0]]
phát, tạo thành chu trình khép kín. Hàm này được cài đặt trong domain/objective.py
thông qua route_length, sử dụng math.fsum để tích lũy chính xác:
def route_length(route: Sequence[int], matrix: Matrix) -> float:
"""Tính từng cạnh và cạnh cuối về 0 đúng một lần; không sửa input."""
validate_route(route, len(matrix))
try:
total = fsum(matrix[route[i]][route[(i+1) % len(route)]] for i in
range
## (len(route)))
except OverflowError as error:
raise ValueError("Tổng khoảng cách vượt miền số hữu hạn.") from error
if not isfinite(total):
raise ValueError("Tổng khoảng cách vượt miền số hữu hạn.")
return total
Mục tiêu: Tìm  sao cho  là nhỏ nhất trong tất cả các hoán vị hợp lệ:
π
## *
## 퐿(π
## *
## )
## 7



π
## *
## =arg
π
min퐿(π)
Một nghiệm  được xem là hợp lệ khi thỏa mãn đồng thời ba điều kiện:
π
- Có đúng  phần tử
## 푛
- Bắt đầu bằng thành phố 0
- Mỗi thành phố từ  đến  xuất hiện đúng một lần
## 0푛−1
1.3. Độ phức tạp và lý do sử dụng thuật toán tìm kiếm
TSP thuộc lớp bài toán NP-Hard. Số lượng hành trình phân biệt với  thành phố
## 푛
(khi cố định điểm xuất phát) là . Với  đã có  hoán
## (푛−1)!푛=109!=362.880
vị, với  con số này vượt . Liệt kê toàn bộ hành trình để tìm
## 푛=201,2×10
## 17
nghiệm tối ưu là điều không khả thi trong thực tế với các bài toán kích thước trung
bình trở lên.
Bảng dưới đây minh họa sự tăng trưởng bùng nổ của không gian tìm kiếm:
Số thành phố ()
## 푛
Số hành trình
## (푛−1)!
## 3 2
## 6 120
## 10 362.880
## 15 87.178.291.200
## 20

## 1,2×10
## 17
## 26

## ≈1,6×10
## 25
Vì vậy, các phương pháp heuristic và metaheuristic, trong đó có Genetic Algorithm
và Elephant Herding Optimization được dùng để tìm nghiệm đủ tốt trong thời gian
hợp lý, thay vì nghiệm tối ưu tuyệt đối.
1.4. Hướng tiếp cận giải quyết
Đồ án triển khai hai thuật toán metaheuristic để giải TSP:
● Genetic Algorithm (GA): Mô phỏng quá trình tiến hóa tự nhiên, duy trì một
quần thể gồm nhiều hành trình ứng viên, chọn lọc các cá thể tốt, kết hợp chúng
để tạo thế hệ mới và áp dụng đột biến để khám phá vùng tìm kiếm mới.
## 8


● Elephant Herding Optimization (EHO): Thuật toán tối ưu mô phỏng hành vi
đàn voi, chia quần thể thành các clan. Trong mỗi clan, các voi thường được kéo
về phía matriarch (voi tốt nhất), matriarch được cập nhật theo tâm clan và voi
kém nhất được thay bằng một cá thể sinh ngẫu nhiên trong miền tìm kiếm. Vì
EHO nguyên bản làm việc trên vector số thực còn lời giải TSP là hoán vị, đồ án
dùng mã hóa Random-Key: mỗi voi là một vector thực, tour được giải mã bằng
sắp xếp (argsort). Biến thể D-EHO (guided-swap, Hamming medoid) được giữ
lại làm phương án so sánh so với Random-Key.
Cả hai thuật toán dùng chung biểu diễn route, hàm mục tiêu
TSPProblem.route_length, cơ chế seed và kết quả RunResult được định nghĩa trong
domain/.


## 9


## CHƯƠNG 2. GIẢI THUẬT DI TRUYỀN
2.1. Giới thiệu về Genetic Algorithm
Genetic Algorithm (GA) là một lớp thuật toán tìm kiếm và tối ưu được Holland giới
thiệu vào những năm 1970, lấy cảm hứng từ quá trình tiến hóa sinh học theo thuyết
chọn lọc tự nhiên của Darwin. Thay vì chỉ duy trì một nghiệm duy nhất, GA duy trì
một quần thể (population) gồm nhiều nghiệm ứng viên, gọi là cá thể (individual).
Trong mỗi vòng lặp (generation), thuật toán:
- Đánh giá chất lượng (fitness) của từng cá thể
- Chọn lọc các cá thể tốt làm cha mẹ (selection)
- Lai ghép (crossover) để tạo cá thể con kế thừa đặc điểm của cha mẹ
- Đột biến (mutation) để duy trì sự đa dạng và khám phá vùng mới
- Hình thành quần thể thế hệ tiếp theo
Ưu điểm của GA so với tìm kiếm cục bộ đơn giản là khả năng khám phá không gian
tìm kiếm song song từ nhiều hướng khác nhau, giảm nguy cơ mắc kẹt tại nghiệm
cục bộ. GA cũng linh hoạt vì không yêu cầu hàm mục tiêu có tính khả vi.
Một điểm khác biệt quan trọng khi áp dụng GA cho TSP là biểu diễn cá thể. Biểu
diễn bit nhị phân thông thường không phù hợp vì một hành trình TSP phải là hoán
vị, không được phép lặp hoặc bỏ sót thành phố. Dự án dùng permutation
representation: mỗi cá thể là một tuple chứa đầy đủ  thành phố, với quy ước thành
## 푛
phố 0 luôn đứng đầu. Các toán tử crossover và mutation chỉ thao tác trên phần tail
(phần route từ vị trí 1 trở đi) để không làm mất tính hợp lệ của hoán vị.

Hình 2.1. Sơ đồ tổng quát của Genetic Algorithm
## 10

## Python

2.2. Cách áp dụng GA cho bài toán TSP
2.2.1. Luồng xử lý tổng quát
Vòng lặp GA được cài đặt tập trung trong algorithms/ga/solver.py. Quy trình một
lần chạy hoàn chỉnh gồm các bước chính như sau:
- Kiểm tra đầu vào: Xác nhận TSPProblem và GAConfig hợp lệ, bao gồm kiểm
tra giới hạn tham số, ma trận khoảng cách và ngân sách tính toán.
- Khởi tạo quần thể: Tạo population_size route ban đầu theo phương thức đã
chọn (ngẫu nhiên, nearest-neighbor hoặc mixed). Mỗi route là hoán vị hợp lệ
với thành phố 0 đứng đầu.
- Đánh giá khởi tạo: Tính chi phí cho toàn bộ quần thể ban đầu bằng
TSPProblem.route_length, đếm số lần đánh giá và lưu global best.
- Ghi snapshot ban đầu (iteration 0): IterationStat lưu best trong quần thể hiện
tại, global best, mean fitness, số evaluations, thời gian và diversity.
- Vòng lặp thế hệ: Với mỗi thế hệ, kiểm tra điều kiện dừng, sao chép elites,
chuẩn bị selection, chọn cha mẹ, lai ghép, đột biến, đánh giá con, áp dụng local
search nếu được bật, cập nhật global best.
- Commit thế hệ: Chỉ commit khi quần thể mới đầy đủ population_size cá thể.
Nếu dừng giữa thế hệ, các candidate đã được đánh giá vẫn được tính vào global
best nhưng quần thể dở dang không được commit.
- Trả kết quả: RunResult chứa global best của toàn bộ lần chạy (không chỉ route
tốt nhất trong quần thể cuối).
Pseudocode vòng lặp GA:
kiểm tra problem và config
rng = Random(config.seed)
population = khởi_tạo(population_size, rng)
costs = [route_length(r) for r in population]
best_route, best_distance = best(population, costs)
ghi snapshot iteration=0

for iteration in 1..min(generations, max_iterations):
kiểm tra stop / time_limit / max_evaluations

next_pop, next_costs = select_elites(population, costs, elite_count)
selector = prepare_selection(population, costs, method, k)
rate = effective_mutation_rate(config, stagnation, diversity)

while len(next_pop) < population_size:
kiểm tra stop
## 11

## Python

p1, p2 = selector.pick(rng), selector.pick(rng)
children = crossover(p1, p2, rng) if rng.random() < crossover_rate else
(p1, p2)
for child in children:
child = mutate(child, rate, rng, mutation_method)
cost = route_length(child)        # evaluations++
cập nhật best_route, best_distance
if local_search_enabled:
child, cost = improve(child, cost, ...)
next_pop.append(child)

commit: population, costs = next_pop, next_costs
cập nhật stagnation, ghi history
kiểm tra STAGNATION

ghi snapshot cuối
trả RunResult(best_route, best_distance, ...)

Hình 2.2. Sơ đồ kiến trúc module và luồng dữ liệu GA.
2.2.2. Khởi tạo quần thể và seed
Module algorithms/ga/initialization.py cung cấp ba phương thức khởi tạo:
a) Random initialization (mặc định)
Mỗi route được sinh bằng cách tạo hoán vị ngẫu nhiên của  thành phố, sau đó xoay
## 푛
để thành phố 0 đứng đầu. Toàn bộ quá trình dùng rng riêng của lần chạy, không ảnh
hưởng RNG toàn cục, đảm bảo tái lập kết quả khi giữ nguyên seed.
def nearest_neighbor(problem: TSPProblem, start: int) -> Route:
"""Tham lam từ start, tie theo city nhỏ nhất; rotate để city 0 đứng đầu."""
remaining = set(range(problem.dimension))
remaining.remove(start)
## 12


route = [start]
while remaining:
row = problem.distance_matrix[route[-1]]
city = min(remaining, key=lambda candidate: (row[candidate],
candidate))
route.append(city)
remaining.remove(city)
zero = route.index(0)
return tuple(route[zero:] + route[:zero])

def initialize(
dimension: int, population_size: int, rng: Random, *,
problem: TSPProblem | None = None, method: str = "random",
nn_seed_fraction: float = 0.25,
) -> list[Route]:
"""Random mặc định; NN đa start hoặc mixed floor(P×fraction), không ép
unique."""
if method == "random":
return [random_permutation(dimension, rng) for _ in
range
## (population_size)]
## ...
count = population_size if method == "nearest_neighbor" else
int(population_size * nn_seed_fraction)
routes: list[Route] = []
while len(routes) < count:
starts = rng.sample(range(dimension), dimension)
for start in starts[:count-len(routes)]:
routes.append(nearest_neighbor(problem, start))
routes.extend(random_permutation(dimension, rng) for _ in
range
## (population_size-count))
return routes
b) Nearest-neighbor initialization (tùy chọn)
Thuật toán tham lam: bắt đầu từ một thành phố, tại mỗi bước chọn thành phố chưa
thăm gần nhất (nếu bằng nhau thì chọn thành phố có chỉ số nhỏ hơn). Mỗi route NN
được sinh từ một điểm bắt đầu khác nhau, tránh nhân bản một route duy nhất.
c) Mixed initialization (tùy chọn)
Kết hợp một phần route NN (tỷ lệ nn_seed_fraction, mặc định 25%) và phần còn lại
là random. Phương án này đặt một số nghiệm chất lượng tốt vào quần thể ban đầu
trong khi vẫn giữ sự đa dạng.
## 13

## Python


Hình 2.3. Sơ đồ ba phương thức khởi tạo quần thể.
2.2.3. Chọn cha mẹ
Module algorithms/ga/selection.py cài đặt ba phương pháp selection, tất cả đều hỗ
trợ minimization (chi phí nhỏ hơn = tốt hơn). Distribution của rank và roulette được
chuẩn bị một lần mỗi thế hệ thông qua prepare_selection, rồi dùng nhiều lần để
chọn cha mẹ, tránh tính lại và đảm bảo nhất quán trong một thế hệ.
a) Tournament Selection (mặc định)
Lấy ngẫu nhiên tournament_size cá thể (mặc định ), chọn cá thể có chi phí
## 푘=3
thấp nhất trong nhóm. Hai lần chọn cha mẹ độc lập nhau, cùng một route có thể
được chọn hai lần.
def pick(self, rng: Random) -> Route:
if self.method == "tournament":
indices = rng.sample(range(len(self.population)),
self.tournament_size)
return self.population[min(indices, key=lambda index:
self.costs[index])]
b) Rank Selection (tùy chọn)
Sắp xếp cá thể từ tốt đến kém, gán trọng số  theo thứ hạng. Cách này
## 푃,푃−1,...,1
làm giảm áp lực chọn lọc khi có vài cá thể vượt trội, giúp duy trì đa dạng quần thể.
## 14


c) Roulette Wheel Selection (tùy chọn)
Chuyển chi phí thành trọng số bằng công thức weight_i = 1 - cost_i / max_cost. Cá
thể có chi phí thấp hơn có trọng số cao hơn và xác suất được chọn lớn hơn. Trường
hợp đặc biệt (tất cả chi phí bằng nhau hoặc max_cost = 0) được xử lý bằng cách
chọn đều.

Hình 2.4. Sơ đồ ba phương pháp Selection.
2.2.4. Lai ghép permutation
Module algorithms/ga/crossover.py cài đặt hai toán tử lai ghép. Cả hai đều chỉ thao
tác trên phần tail (vị trí 1 trở đi), không đổi vị trí thành phố 0, đảm bảo con sinh ra
là permutation hợp lệ.
a) Order Crossover - OX (mặc định)
OX bảo tồn thứ tự tương đối của các thành phố từ cha mẹ. Thuật toán:
- Chọn ngẫu nhiên hai vị trí cắt left, right trên tail
- Sao chép đoạn [left:right] từ cha thứ nhất sang con ở cùng vị trí
- Duyệt cha thứ hai theo thứ tự vòng (bắt đầu ngay sau vị trí right), bỏ các thành
phố đã có
- Điền các thành phố còn lại vào các vị trí trống của con theo thứ tự vòng
## 15

## Python

def order_crossover(parent1: Route, parent2: Route, rng: Random) ->
tuple[Route, Route]:
"""OX hai điểm trên tail; fill vòng từ sau đoạn cắt; parent bất biến."""
a, b = parent1[1:], parent2[1:]
left, right = sorted(rng.sample(range(len(a)), 2))
right += 1
def child(first: Route, second: Route) -> Route:
result = [-1] * len(first)
result[left:right] = first[left:right]
used = set(first[left:right])
values = [city for city in second[right:] + second[:right] if city
not
in used]
positions = list(range(right, len(first))) + list(range(left))
for position, value in zip(positions, values):
result[position] = value
return (0, *result)
return child(a, b), child(b, a)
Ví dụ minh họa OX:
## 0 1 2 3 4 5 6
## Cha 1 0 1 2 3 4 5 6
## Cha 2 0 4 1 6 2 5 3
## Con 1 0 6 2 3 5 4 1
(Đoạn giữ lại từ Cha 1: vị trí 1-2, điền từ Cha 2 theo thứ tự vòng)
## 16

## Python


Hình 2.5 - Minh họa toán tử Order Crossover (OX)
b) Partially Mapped Crossover - PMX (tùy chọn)
PMX dùng ánh xạ giữa đoạn của hai cha mẹ để giải quyết xung đột thành phố:
- Giữ đoạn [left:right] từ cha thứ nhất ở cùng vị trí trong con
- Với mỗi thành phố của cha thứ hai nằm ngoài đoạn, theo chuỗi ánh xạ cho đến
khi tìm được thành phố chưa có trong đoạn giữ
def partially_mapped_crossover(
parent1: Route, parent2: Route, rng: Random
) -> tuple[Route, Route]:
"""PMX trên tail: giữ segment, giải collision bằng chuỗi ánh xạ A→B."""
first, second = parent1[1:], parent2[1:]
left, right = sorted(rng.sample(range(len(first)), 2))
right += 1

def child(kept: Route, donor: Route) -> Route:
result = list(donor)
result[left:right] = kept[left:right]
mapping = dict(zip(kept[left:right], donor[left:right]))
for index in (*range(left), *range(right, len(kept))):
## 17

## Python

city = donor[index]
while city in mapping:
city = mapping[city]
result[index] = city
return (0, *result)
return child(first, second), child(second, first)
2.2.5. Đột biến
Module algorithms/ga/mutation.py cài đặt bốn toán tử đột biến. Đột biến được áp
dụng với một xác suất Bernoulli trên mỗi cá thể con, không phải trên từng thành
phố, nên mutation_rate có cùng ý nghĩa giữa các phương pháp. Mọi toán tử đều giữ
thành phố 0 đứng đầu và không làm thay đổi route cha (immutable parent).
def mutate(route: Route, rate: float, rng: Random, method: str = "inversion")
## -> Route:
"""Một xác suất/cá thể; đảo đoạn gồm cả hai đầu, không sửa parent."""
if rng.random() >= rate:
return tuple(route)
result = list(route)
i, j = rng.sample(range(1, len(route)), 2)
if method == "swap":
result[i], result[j] = result[j], result[i]
elif method == "insertion":
result.insert(j, result.pop(i))
else:
i, j = sorted((i, j))
segment = result[i:j+1]
if method == "inversion":
## 18


segment.reverse()
else:  # scramble
rng.shuffle(segment)
result[i:j+1] = segment
return tuple(result)
a) Inversion Mutation (mặc định)
Chọn ngẫu nhiên hai vị trí trên tail, đảo ngược thứ tự của đoạn giữa hai vị trí đó (kể
cả hai đầu).
Hình 2.6 - Minh họa toán tử Inversion Mutation
Ví dụ Inversion: Route (0, 1, 2, 3, 4, 5, 6), chọn vị trí 2 và 5 → đảo đoạn [2, 3, 4, 5]
→ kết quả (0, 1, 5, 4, 3, 2, 6)
b) Swap Mutation (tùy chọn)
Chọn ngẫu nhiên hai vị trí khác nhau trên tail và hoán đổi hai thành phố tại hai vị trí
đó.
c) Insertion Mutation (tùy chọn)
Lấy thành phố tại vị trí i ra khỏi route, rồi chèn vào vị trí j (vị trí mới sau khi pop).
Thao tác này di chuyển một thành phố đến vị trí mới trong hành trình.
d) Scramble Mutation (tùy chọn)
Chọn ngẫu nhiên một đoạn trên tail rồi xáo trộn thứ tự các thành phố trong đoạn đó
bằng Fisher-Yates shuffle.
Sơ đồ so sánh bốn phương pháp đột biến:
## 19

## Python


Hình 2.7. Sơ đồ so sánh bốn phương pháp đột biến.
2.2.6. Elitism và global best
Elitism là cơ chế bảo tồn elite_count cá thể tốt nhất của quần thể hiện tại, sao chép
trực tiếp sang quần thể kế tiếp cùng với fitness đã biết (không đánh giá lại). Module
algorithms/ga/survivor.py cài đặt việc này:
def select_elites(population: list[Route], costs: list[float], count: int) ->
tuple[list[Route], list[float]]:
"""Giữ count index tốt nhất, thứ tự tie ổn định; tái dùng fitness."""
indices = sorted(range(len(population)), key=lambda i: costs[i])[:count]
return [population[i] for i in indices], [costs[i] for i in indices]
Điểm quan trọng: fitness không được gán lại về 0 khi sao chép elites, điều đó sẽ làm
sai thứ tự minimization. Kích thước quần thể luôn được duy trì đủ population_size
cá thể ngay cả khi population_size là số lẻ.
Global Best Archive là cơ chế riêng biệt với elitism. Mỗi lần một route con được
đánh giá (kể cả trong phần route chưa commit), nếu chi phí nhỏ hơn global best
hiện tại thì archive được cập nhật ngay lập tức. Kết quả cuối cùng là global best của
toàn bộ lần chạy, không phải chỉ trong quần thể cuối. Đây là thiết kế quan trọng:
## 20

## Python

ngay cả khi thuật toán bị dừng giữa một thế hệ, nghiệm tốt nhất từng gặp vẫn được
giữ lại.
def evaluate_candidate(route: tuple[int, ...]) -> float:
nonlocal evaluations, best_route, best_distance
cost = problem.route_length(route)
evaluations += 1
if cost < best_distance:
best_route, best_distance = route, cost
return cost
2.2.7. Điều kiện dừng và lịch sử
GA kiểm tra các điều kiện dừng tại các điểm an toàn (cooperative stopping), không
phải hard real-time:
Bảng 2.1. Điều kiện dừng và mã lý do dừng của thuật toán GA.
Điều kiện dừng stopping_reason Mô tả
Hết số generation MAX_ITERATIONS Đạt min(generations, max_iterations)
thế hệ hoàn chỉnh
Hết ngân sách
đánh giá
MAX_EVALUATIONS  Tổng lần gọi route_length ≥
max_evaluations
Hết thời gian  TIME_LIMIT  Thời gian thực tế ≥
time_limit_seconds
Yêu cầu dừng  CANCELLED  stop_requested() trả True
Trì trệ  STAGNATION  stagnation_patience thế hệ liên tiếp
không cải thiện global best
Lưu ý: max_evaluations phải đủ ít nhất cho quần thể ban đầu (tức ≥
population_size). Điều kiện STAGNATION chỉ hoạt động khi được bật trong cấu
hình.
Cấu trúc lịch sử (RunResult và IterationStat):
## 21

## Python

Mỗi snapshot lịch sử (IterationStat) lưu: iteration, best_current (best trong quần thể
đã commit), best_so_far (global best), mean_fitness, evaluations tích lũy,
elapsed_seconds và population_diversity. record_history_every kiểm soát tần suất
ghi snapshot trung gian. Luôn có snapshot iteration=0 (sau khởi tạo) và snapshot
cuối (khi kết thúc).
Sơ đồ điều kiện dừng:

Hình 2.8. Sơ đồ điều kiện dừng GA.
2.2.8. Các phương án nâng cao
Ngoài pipeline mặc định, dự án cài đặt thêm một số tính năng tùy chọn:
a) Stagnation Stopping
Dừng thuật toán sớm khi quần thể không cải thiện global best trong
stagnation_patience thế hệ liên tiếp. Biến stagnation được reset về 0 mỗi khi global
best cải thiện và tăng thêm 1 sau mỗi thế hệ đầy đủ không cải thiện.
b) Adaptive Mutation
Điều chỉnh mutation rate động theo mức trì trệ và đa dạng của quần thể. Module
algorithms/ga/monitoring.py cài đặt hai hàm:
def population_diversity(population: list[Route]) -> float:
## 22

## Python

"""(unique symmetric tours-1)/(P-1); route đảo chiều được coi tương
đương."""
if len(population) <= 1:
return 0.0
canonical = {min(route, (0, *route[:0:-1])) for route in population}
return (len(canonical)-1) / (len(population)-1)
def effective_mutation_rate(config: GAConfig, stagnation: int, diversity:
float) -> float:
"""Tăng tuyến tính theo stagnation; diversity≤0.1 đặt pressure tối thiểu
## 0.5."""
if not config.adaptive_mutation:
return config.mutation_rate
base = min(config.adaptive_max_rate, max(config.adaptive_min_rate,
config.mutation_rate))
pressure = min(1.0, stagnation / config.adaptive_patience)
if diversity <= 0.1:
pressure = max(pressure, 0.5)
return base + (config.adaptive_max_rate - base) * pressure
Khi diversity thấp () hoặc stagnation cao, áp lực được tăng lên, mutation rate
## ≤0.1
tăng theo để khám phá thêm.
c) Bounded 2-opt Local Search
Module algorithms/ga/local_search.py cài đặt tìm kiếm cục bộ 2-opt theo chiến lược
first-improvement: với mỗi cặp  theo thứ tự tăng dần, thử đảo đoạn route[i..j]
## (푖,푗)
và chấp nhận ngay nếu cải thiện chi phí, sau đó restart scan từ đầu.
def improve(
route: Route, cost: float, *, evaluate: Callable[[Route], float],
should_stop: Callable[[], str | None], max_moves: int, max_probes: int,
## 23


) -> LocalSearchResult:
"""First improvement theo i,j tăng dần; restart sau move, giữ 0 và
parent."""
probes, moves = 0, 0
while moves < max_moves and probes < max_probes:
improved = False
for left in range(1, len(route)-1):
for right in range(left+1, len(route)):
if should_stop() or probes >= max_probes:
return LocalSearchResult(route, cost, probes, moves, ...)
candidate = route[:left] + route[left:right+1][::-1] +
route[right+
## 1:]
candidate_cost = evaluate(candidate)   # đây là full
objective call
probes += 1
if candidate_cost < cost:
route, cost = candidate, candidate_cost
moves += 1
improved = True
break
if improved:
break
if not improved:
break
return LocalSearchResult(route, cost, probes, moves, None)
Điểm quan trọng: Mỗi probe 2-opt gọi một lần evaluate đầy đủ và được tính vào
evaluations tổng. Điều này có nghĩa 2-opt cạnh tranh ngân sách evaluations với các
thế hệ GA.
## 24


2.2.9. Tổ chức mã nguồn

Hình 2.9. Sơ đồ kiến trúc mô-đun và luồng tương tác dữ liệu
Mã nguồn dự án được thiết kế theo kiến trúc mô-đun, phân tách rõ ràng thành 5 khối
chức năng chính để dễ bảo trì và mở rộng. Người dùng tương tác thông qua tầng Giao
diện (gui/, cli.py) để thiết lập tham số, trực quan hóa biểu đồ và xuất kết quả, trong khi
khối Dữ liệu & Thực nghiệm (data/, experiments/) phụ trách nạp ma trận khoảng cách
và chạy đánh giá. Mọi định nghĩa bài toán, hàm tính độ dài lộ trình và chuẩn giao tiếp
đều được quy về khối Miền dùng chung (domain/), tạo nền tảng để hai thuật toán độc
lập là GA (algorithms/ga/) và EHO (algorithms/eho/) chia nhỏ từng bước xử lý
chuyên biệt (như khởi tạo, lai ghép, đột biến, 2-opt hay cập nhật, tách bầy) nhưng vẫn
tuân thủ chung một quy chuẩn đầu vào - đầu ra.


## 25


## CHƯƠNG 3. THUẬT TOÁN ELEPHANT HERDING
## OPTIMIZATION
3.1. Tổng quan về Elephant Herding Optimization
3.1.1. Khái niệm EHO
Elephant Herding Optimization (EHO) là thuật toán tối ưu hóa dựa trên bầy đàn do
Wang, Deb và Coelho đề xuất năm 2015, mô phỏng hành vi sống theo đàn của loài
voi. Quần thể được chia thành nhiều nhóm gọi là clan. Mỗi cá thể là một lời giải và
được đánh giá bằng hàm mục tiêu. EHO dùng hai toán tử cập nhật vị trí: toán tử cập
nhật clan (clan updating operator) và toán tử tách đàn (separating operator).
Trong đồ án này, thuật toán EHO nguyên bản được kết hợp với mã hóa Random-Key
nhằm ánh xạ trực tiếp từ không gian vector thực sang không gian hoán vị của bài toán
TSP mà vẫn giữ nguyên vẹn cấu trúc các phương trình cập nhật.
3.1.2. Nguyên lý hành vi đàn voi
Hành vi bầy đàn của loài voi trong EHO được mô hình hóa thông qua ba quy tắc cốt
lõi:
- Số voi trong mỗi clan là cố định. Khi một voi rời clan thì một voi mới thay vào vị
trí đó.
- Ở mỗi thế hệ, một số lượng cố định voi đực rời khỏi đàn gia đình để sống riêng.
- Các voi trong mỗi clan sống dưới sự dẫn dắt của matriarch.
Trong thuật toán, matriarch là cá thể tốt nhất của clan, còn voi đực rời đàn là cá thể
kém nhất.
3.1.3. Các thành phần chính của EHO
Thuật toán Elephant Herding Optimization (EHO) mô phỏng hành vi sống theo đàn
của voi, trong đó quần thể được chia thành  clan, mỗi clan gồm  cá thể voi. Các
## 푁
## 푐
## 푚
thành phần chính bao gồm:
- Clan: Nhóm các cá thể voi trong quần thể.
- Matriarch: Cá thể voi có giá trị hàm mục tiêu tốt nhất trong mỗi clan, đóng vai trò
dẫn dắt, ký hiệu là .
## 푝
## 푏푒푠푡, 푐
- Tâm clan (Clan center):  , là vị trí trung bình đại diện cho các cá thể voi
## 푝
## 푐푒푛푡푒푟, 푐
trong clan.
## 26


- Clan updating operator: Cập nhật vị trí voi thường dựa trên ảnh hưởng của Matriarch
và cập nhật Matriarch theo tâm clan.
- Separating operator: Thay thế cá thể voi kém nhất của mỗi clan bằng một vị trí mới
trong miền tìm kiếm.
Các phương trình cập nhật của EHO:
- Cập nhật vị trí voi thường
Voi thường  của clan  được cập nhật theo vị trí của Matriarch:
## 푗푐
## (3.1)
## 푝
## 푗,푐
## 푡+1
## =푝
## 푗,푐
## 푡
## +α·(푝
## 푏푒푠푡,푐
## 푡
## −푝
## 푗,푐
## 푡
## )·푟
- Cập nhật vị trí Matriarch
Matriarch được cập nhật theo tâm clan:
## (3.2)
## 푝
## 푏푒푠푡,푐
## 푡+1
## =β·푝
## 푐푒푛푡푒푟,푐
## 푡
- Tính tâm clan
Tâm clan được tính bằng trung bình cộng vị trí của tất cả cá thể voi trong clan:
## (3.3)
## 푝
## 푐푒푛푡푒푟,푐
## 푡
## =
## 1
## 푛
## 푐
## 푗=1
## 푛
## 푐
## ∑푝
## 푗,푐
## 푡
- Thay thế voi kém nhất
Voi có giá trị hàm mục tiêu kém nhất trong mỗi clan được thay thế bằng một vị trí mới
được sinh ngẫu nhiên trong miền tìm kiếm:
## (3.4)
## 푝
## 푤표푟푠푡,푐
## 푡+1
## =푝
## 푚푖푛,푐
## +푟·(푝
## 푚푎푥,푐
## −푝
## 푚푖푛,푐
## +1)
Trong đó:
-  là các hệ số điều chỉnh, kiểm soát mức độ dịch chuyển vị trí của voi.
α,β∈[0,1]
-  là số ngẫu nhiên tuân theo phân phối đều trên đoạn từ 0 đến 1.
## 푟∼푈[0,1]
-  là số cá thể voi trong clan .
## 푛
## 푐
## 푐
-  là vị trí của Matriarch trong clan .
## 푝
## 푏푒푠푡,푐
## 푐
## 27


-  là vị trí tâm của clan .
## 푝
## 푐푒푛푡푒푟,푐
## 푐
-  là vị trí của cá thể voi kém nhất trong clan .
## 푝
## 푤표푟푠푡,푐
## 푐
-  và  lần lượt là cận dưới và cận trên của miền tìm kiếm.
## 푝
## 푚푖푛,푐
## 푝
## 푚푎푥,푐
-  là thế hệ hiện tại,  là thế hệ tiếp theo.
## 푡푡+1
Số ngẫu nhiên  được sinh độc lập cho từng chiều của vector nhằm tăng tính đa dạng
## 푟
khi dịch chuyển trong không gian tìm kiếm.
3.2. Áp dụng EHO cho bài toán TSP
3.2.1. Mã hóa Random-Key và hàm mục tiêu
Các phương trình (3.1) - (3.4) của thuật toán EHO sử dụng phép cộng, trừ và tính
trung bình cộng trên vector thực nên không thể áp dụng trực tiếp lên hoán vị. Để giải
quyết vấn đề này, đồ án sử dụng phương pháp mã hóa Random-Key (Bean, 1994).
- Biểu diễn cá thể: Với  thành phố, mỗi cá thể voi được biểu diễn bằng một vector
## 푛
thực có độ dài :
## 푛−1

## 푥=(푥
## 1
## ,푥
## 2
## ,...,푥
## 푛−1
## )∈[퐿퐵,푈퐵]
## 푛−1
Trong đó, khóa  tương ứng với thành phố , với .
## 푥
## 푘
## 푘푘=1,2,...,푛−1
- Giải mã (Decoding): Sắp xếp các thành phố từ 1 đến  theo thứ tự tăng dần
## 푛−1
của khóa tương ứng (argsort). Khi hai khóa bằng nhau, thành phố có chỉ số nhỏ hơn
được xếp trước. Thành phố 0 luôn được đặt ở đầu hành trình. Nhờ đó, mọi vector thực
đều có thể giải mã thành một hoán vị hợp lệ mà không cần thực hiện bước sửa lỗi.
- Hàm mục tiêu (Objective Function): Hàm mục tiêu là tổng chiều dài hành trình
sau khi giải mã. Với một hành trình , chiều dài tour được tính như sau:
π

## 퐿(π)=
## 푖=0
## 푛−2
## ∑퐷[π
## 푖
## ,π
## 푖+1
## ]+퐷[π
## 푛−1
## ,π
## 0
## ]
Trong đó,  là khoảng cách giữa hai thành phố liên tiếp và  là
## 퐷[π
## 푖
## ,π
## 푖+1
## ]퐷[π
## 푛−1
## ,π
## 0
## ]
khoảng cách từ thành phố cuối cùng quay trở lại thành phố xuất phát, như đã trình bày
trong Chương 1.
Hàm giải mã được cài đặt trong tệp continuous_ops.py:
## 28

## Python

def decode_random_key(position):
order = sorted(range(1, len(position) + 1),
key=lambda city: (position[city - 1], city))
return (0, *order)
Bảng 3.1. Thành phần EHO và cách áp dụng cho bài toán TSP
Thành phần
## EHO
Công thức
chuẩn EHO
Cách áp dụng trong chương trình
Cá thể (voi)
Vector vị trí
## 푝
## 푗,푐
Vector thực độ dài  trong , giải mã
## 푛−1[퐿퐵,푈퐵]
thành tour bằng argsort.
## Clan
Nhóm  voi
## 푛
## 푐
Nhóm gồm  vector.
## 푚
## Matriarch
Voi có fitness
tốt nhất
Vector có tour ngắn nhất trong clan.
Tâm clan
Trung bình cộng
## (3.3)
Trung bình cộng từng chiều của các vector trong
clan.
Cập nhật voi
thường
(3.1), tham số
α
Giữ nguyên công thức trên vector thực.
Cập nhật
## Matriarch
(3.2), tham số
β
Giữ nguyên: Matriarch mới bằng  nhân tâm clan.
β
Tách đàn (3.4)
Giữ nguyên: voi kém nhất được thay bằng vector
mới theo (3.4).
Lưu nghiệm
tốt nhất
## Biến
## 푝푏푒푠푡
best_route, best_distance, best_position được lưu
riêng, không chèn lại vào quần thể.
3.2.2. Phân chia quần thể thành các Clan
Quần thể được chia thành  clan, mỗi clan có  cá thể voi. Do đó, tổng số cá thể voi
## 푁
## 푐
## 푚
trong quần thể là:

## 푁=푁
## 푐
## ·푚
Mỗi cá thể voi được khởi tạo bằng một vector thực có các giá trị được sinh ngẫu nhiên
theo phân phối đều trong khoảng . Công thức khởi tạo cho từng chiều  được
## [퐿퐵,푈퐵]푘
xác định như sau:

## 푥
## 푘
## =퐿퐵+(푈퐵−퐿퐵)·푟
## 29

## Python

Trong đó:
## 푟∼푈[0,1]
Mỗi cá thể voi được lưu kèm hành trình sau giải mã và chi phí tương ứng. Trong mỗi
clan, cá thể có chi phí nhỏ nhất đảm nhận vai trò Matriarch, còn cá thể có chi phí lớn
nhất được xác định là voi kém nhất.

Hình 3.1. Sơ đồ thao tác chính trên một Clan (Random-Key).
3.2.3. Cập nhật Matriarch
Matriarch của mỗi clan được cập nhật bằng cách nhân hệ số  với tâm clan theo
β
phương trình (3.2) và (3.3).
Quá trình thực hiện gồm hai bước:
Bước 1: Tính tâm clan theo phương trình (3.3)

## 푝
## 푐푒푛푡푒푟,푐
## 푡
## =
## 1
## 푛
## 푐
## 푗=1
## 푛
## 푐
## ∑푝
## 푗,푐
## 푡
Bước 2: Cập nhật Matriarch theo phương trình (3.2)

## 푝
## 푏푒푠푡,푐
## 푡+1
## =β . 푝
## 푐푒푛푡푒푟,푐
## 푡

Đoạn mã thực hiện:
center = clan_center_continuous(positions)                 # (3.3)
candidate_pos = update_matriarch_continuous(center, beta)  # (3.2)
Lưu ý khi sử dụng Random-Key:
## 30


Phép nhân  với  chỉ làm thay đổi thang đo của vector mà không làm
β . 푝
## 푐푒푛푡푒푟,푐
## 푡
β>0
thay đổi thứ tự tương đối giữa các khóa. Vì vậy, tour giải mã của Matriarch mới trùng
với tour giải mã từ tâm clan và không phụ thuộc trực tiếp vào giá trị .
β
Tham số  chỉ tác động gián tiếp đến quá trình tìm kiếm: vector Matriarch bị co về
β
gần 0, từ đó làm thay đổi hướng kéo trong phương trình (3.1) ở thế hệ kế tiếp.
Khi , tất cả các khóa đều bằng 0 và tour giải mã trở thành:
β=0

π=(0,1,2,...,푛−1)
Một hệ quả đáng chú ý là Matriarch cũ bị thay thế hoàn toàn, do đó tour tốt nhất của
clan không còn được đảm bảo nằm trong quần thể ở thế hệ sau. Nghiệm tốt nhất toàn
cục được lưu riêng trong biến pbest để tránh mất nghiệm tốt trong quá trình tìm kiếm
## (mục 3.2.6).

Hình 3.2. Luồng giải mã Random-Key và tính tâm Clan bằng trung bình cộng.
3.2.4. Di chuyển voi thường (Clan Updating Operator)
Mỗi voi thường (không phải Matriarch và không thuộc diện tách đàn) được cập nhật
vị trí theo phương trình (3.1).
Công thức cập nhật vị trí của voi thường được biểu diễn như sau:
## 31

## Python


## 푝
## 푗,푐
## 푡+1
## =푝
## 푗,푐
## 푡
## +α·(푝
## 푏푒푠푡,푐
## 푡
## −푝
## 푗,푐
## 푡
## )·푟
Trong đó, vector ngẫu nhiên  được sinh riêng cho từng chiều của vector vị trí, với
## 푟
mỗi thành phần tuân theo phân phối đều trên đoạn từ 0 đến 1:

## 푟
## 푑
## ∼푈[0,1]
Đoạn mã thực hiện:
def update_elephant_continuous(current, pbest, alpha, rng):
return tuple(current[d] + alpha * (pbest[d] - current[d]) * rng.random()
for d in range(len(current)))
Hệ số  điều khiển mức độ dịch chuyển của voi thường về phía Matriarch:
α
- Khi , voi giữ nguyên vị trí hiện tại.
α=0
- Khi , voi có thể dịch chuyển đến vị trí Matriarch nếu giá trị ngẫu nhiên ở
α=1
chiều tương ứng bằng 1.
Nhờ việc sinh số ngẫu nhiên độc lập cho từng chiều, các cá thể voi có thể di chuyển
theo những hướng khác nhau trong không gian tìm kiếm, góp phần duy trì tính đa
dạng của quần thể.

Hình 3.3. Sơ đồ quy trình cập nhật voi thường (Clan Updating Operator theo
phương trình 3.1).
3.2.5. Tách đàn (Separating Operator)
Ở mỗi thế hệ, cá thể voi có chi phí lớn nhất trong mỗi clan (không bao gồm Matriarch)
được thay thế bằng một vị trí mới theo phương trình (3.4).
Công thức tách đàn được biểu diễn như sau:

## 푝
## 푤표푟푠푡,푐
## 푡+1
## =푝
## 푚푖푛,푐
## +푟·(푝
## 푚푎푥,푐
## −푝
## 푚푖푛,푐
## +1)
Trong đó, vector ngẫu nhiên  được sinh độc lập cho từng chiều của vector vị trí.
## 푟
## 32

## Python

Đoạn mã thực hiện:
def separate_position_continuous(dimension, lb, ub, rng):
scale = ub - lb + 1.0
return tuple(lb + rng.random() * scale for _ in range(dimension - 1))
Theo phương trình (3.4), giá trị mới có thể vượt ngưỡng  tối đa 1 đơn vị và không
## 푈퐵
cần thực hiện thao tác cắt giá trị về biên. Đặc điểm này không ảnh hưởng đến tính hợp
lệ của tour vì thứ tự các thành phố sau giải mã chỉ phụ thuộc vào quan hệ so sánh giữa
các khóa.
Số lượng cá thể voi bị tách trong mỗi clan được cấu hình thông qua tham số
separation_count_per_clan, với giá trị mặc định là 1.

Hình 3.4. Sơ đồ quy trình Separating Operator theo phương trình (3.4).
3.2.6. Lưu nghiệm tốt nhất (pbest)
Trong quá trình thực hiện thuật toán EHO, chương trình duy trì một biến riêng để lưu
trữ nghiệm tốt nhất toàn cục (pbest). Nghiệm này được cập nhật sau mỗi lần đánh giá
các cá thể trong quần thể.
Cụ thể, nếu chi phí của hành trình mới nhỏ hơn giá trị best_distance hiện tại, chương
trình sẽ cập nhật đồng thời ba thông tin:
- best_route: Lưu hành trình tốt nhất tìm được.
- best_distance: Lưu tổng chiều dài của hành trình tốt nhất.
- best_position: Lưu vector Random-Key tương ứng với hành trình tốt nhất.
Điều kiện cập nhật nghiệm tốt nhất được biểu diễn như sau:
## 33



## 퐿(π
## 푛푒푤
## )<푏푒푠푡_푑푖푠푡푎푛푐푒
Khi điều kiện trên được thỏa mãn, các giá trị nghiệm tốt nhất được cập nhật:

## 푏푒푠푡_푑푖푠푡푎푛푐푒=퐿(π
## 푛푒푤
## )
Quần thể mới sẽ thay thế hoàn toàn quần thể cũ sau mỗi thế hệ. Nghiệm tốt nhất toàn
cục được lưu riêng và không được chèn ngược trở lại quần thể trong cơ chế mặc định.
Ngoài ra, chương trình cung cấp tham số preserve_global_best (mặc định là False) để
bật cơ chế Elitism. Khi được kích hoạt, nghiệm tốt nhất toàn cục sẽ được chèn vào
clan đầu tiên, thay thế cá thể voi kém nhất không phải Matriarch.
Đây là cơ chế mở rộng được bổ sung nhằm khảo sát thực nghiệm và đánh giá ảnh
hưởng của việc bảo tồn nghiệm tốt nhất đến hiệu quả tìm kiếm của thuật toán (xem
mục 4.6).

Hình 3.5. Sơ đồ cơ chế lưu nghiệm tốt nhất toàn cục (pbest).
3.3. Quy trình hoạt động của EHO
3.3.1. Sơ đồ luồng thuật toán

Hình 3.6. Sơ đồ luồng thuật toán EHO
3.3.2. Giả mã (Pseudocode)
Giả mã thuật toán EHO kết hợp giải mã Random-Key:
## 34

## Python

Input : ma trận khoảng cách D, số clan N_c, số voi mỗi clan m, alpha, beta, LB,
UB, số voi tách mỗi clan s, điều kiện dừng
Output: tour tốt nhất và độ dài tour

Khởi tạo N_c clan, mỗi clan m vector x ~ U[LB, UB]^(n-1)
Giải mã và đánh giá mọi voi; pbest = voi tốt nhất toàn quần thể

Trong khi chưa gặp điều kiện dừng:
Với mỗi clan c:
matriarch = voi có chi phí nhỏ nhất
center = trung bình cộng các vector của clan (
## 3.3)
separated = s voi có chi phí lớn nhất, không tính matriarch
Với mỗi voi j của clan:
Nếu j là matriarch: x_new = beta * center (
## 3.2)
Nếu j thuộc separated: x_new = LB + r * (UB - LB +
## 1) (3.4)
Ngược lại: x_new = x_j + alpha*(x_matriarch - x_j)*r (
## 3.1)
tour = giải_mã(x_new); cost = L(tour)
Nếu cost < chi phí pbest: cập nhật pbest
Quần thể mới thay quần thể cũ
Trả về pbest
3.3.3. Giải thích quá trình cập nhật một thế hệ
Quá trình cập nhật một thế hệ của EHO gồm năm bước:
- Khởi tạo: Tạo N_c clan, mỗi clan gồm m vector Random-Key được sinh ngẫu
nhiên trong khoảng [LB, UB]. Giải mã và đánh giá để xác định pbest ban đầu.
- Xác định vai trò: Trong mỗi clan, chọn voi có chi phí nhỏ nhất làm matriarch,
tính tâm clan theo công thức (3.3) và chọn s voi có chi phí lớn nhất (không tính
matriarch) làm nhóm bị tách.
- Cập nhật vị trí: Matriarch di chuyển theo công thức (3.2), các voi thông thường
di chuyển về phía matriarch theo công thức (3.1), còn voi bị tách được khởi tạo
lại vị trí theo công thức (3.4).
- Đánh giá: Giải mã các vector mới thành hành trình TSP, tính tổng khoảng cách
và cập nhật pbest nếu tìm được nghiệm tốt hơn.
- Thay thế quần thể: Sau khi hoàn thành cập nhật tất cả clan, quần thể mới thay
thế quần thể cũ. Nếu dừng giữa thế hệ do giới hạn ngân sách hoặc thời gian,
giữ quần thể ở thế hệ hoàn chỉnh gần nhất, đồng thời bảo toàn pbest.
Ví dụ minh họa: Xét bộ dữ liệu 06Cities-1248 với một clan gồm 5 voi, α = 0,5, β =
0,1 và [LB, UB] = [-5,12; 5,12].
Bước 1: Khởi tạo và đánh giá
## 35


Voi Vector Random-Key Chi phí
## 1 (2,31; -1,74; 4,05; -3,20; -0,88)  2181
## 2 (-4,10; 3,52; -0,67; 1,95; -2,43) 1522
## 3 (1,26; 2,84; -3,91; -0,52; 4,37) 1979
## 4 (-0,35; -4,66; 2,18; 3,74; 1,09) 1945
## 5 (3,88; 0,41; -2,75; -1,30; -4,52) 1498
Voi 5 được chọn làm matriarch, voi 1 là cá thể bị tách. Tâm clan:

## 푝
## 푐푒푛푡푒푟
## =(0,600; 0,074; −0,220; 0,134; −0,122)
Bước 2: Cập nhật và đánh giá
Sau khi áp dụng ba công thức cập nhật, kết quả chi phí thu được:
Voi Vai trò Chi phí mới
1 Bị tách 1522
## 2 Thường 2101
## 3 Thường 1979
## 4 Thường 2414
## 5 Matriarch 1995
Kết quả cho thấy voi 1 có chi phí thấp nhất trong quần thể mới là 1522. Tuy nhiên,
nghiệm tốt nhất trước cập nhật có chi phí 1498 nên pbest vẫn được giữ nguyên.
Qua ví dụ, có thể thấy matriarch cũ không nhất thiết được giữ lại sau khi cập nhật.
Mặc dù chất lượng quần thể mới có thể giảm, cơ chế lưu trữ pbest giúp thuật toán bảo
toàn nghiệm tốt nhất đã tìm được.
3.4. Triển khai thuật toán trong chương trình
3.4.1. Cấu trúc các module
Chương trình được tổ chức thành các module riêng biệt nhằm phân chia chức năng và
thuận tiện cho việc quản lý, kiểm thử và mở rộng thuật toán. Các module chính được
mô tả trong bảng sau:
## 36


Bảng 3.2. Cấu trúc các module trong chương trình
Module Trách nhiệm
solver.py
Điều phối thuật toán, lựa chọn biến thể và thực thi vòng lặp
EHO Random-Key thông qua _solve_random_key.
continuous_ops.py
Xử lý mã hóa và cập nhật Random-Key, bao gồm giải mã, khởi
tạo vị trí, tính tâm clan và các công thức cập nhật (3.1)-(3.4).
clans.py,
discrete_ops.py,
separation.py
Triển khai các thành phần của biến thể D-EHO dùng để đối
chứng (mục 3.6).
objective.py Kiểm tra tính hợp lệ của hành trình và tính tổng khoảng cách.
Sơ đồ kết nối các thành phần chương trình:

Hình 3.7. Sơ đồ kết nối các thành phần chương trình EHO.
3.4.2. Các tham số cấu hình
Các tham số trong EHOConfig (domain/models.py), biến thể mặc định là
random_key:
Bảng 3.3. Các tham số trong EHOConfig
Tham số Giá trị mặc định Ý nghĩa
variant random_key
random_key (EHO nguyên bản) hoặc
discrete (D-EHO)
clan_count 4 Số clan N_c
elephants_per_clan 20 Số voi mỗi clan m
alpha 0,5 Hệ số kéo voi về matriarch (3.1)
## 37


beta 0,1 Hệ số cập nhật matriarch (3.2)
separation_count_per
## _clan
1 Số voi bị tách mỗi clan (3.4)
lower_bound -5,12 Cận dưới LB của khóa
upper_bound 5,12 Cận trên UB của khóa
preserve_global_best False
False: lưu pbest ở biến riêng (mặc
định), True: chèn lại vào clan đầu
(elitism mở rộng)
iterations 250 Số thế hệ tối đa
seed 42 Hạt giống ngẫu nhiên
Bộ tham số mặc định được thiết lập với α = 0,5, β = 0,1 và miền khóa [-5,12; 5,12].
Các điều kiện kiểm tra hợp lệ chính gồm: mỗi clan có ít nhất 3 voi, tối thiểu 2 clan; α,
β ∈ [0, 1]; LB < UB; số voi bị tách nhỏ hơn kích thước clan; max_evaluations phải
đủ để đánh giá quần thể ban đầu.
3.4.3. Điều kiện dừng và quản lý đánh giá
Solver dừng khi đạt giới hạn số thế hệ (MAX_ITERATIONS), số lần đánh giá
(MAX_EVALUATIONS), thời gian (TIME_LIMIT) hoặc có yêu cầu dừng
(CANCELLED). Nếu chạy đủ G thế hệ và không dừng sớm, số lần đánh giá hàm mục
tiêu là:
## 퐸푣푎푙푢푎푡푖표푛푠=푁
## 푐
## ·푚·(퐺+1)
(đánh giá quần thể ban đầu một lần, rồi mỗi voi một lần ở mỗi thế hệ). Nếu dừng giữa
thế hệ thì quần thể dở dang không được thay, còn pbest vẫn giữ nghiệm tốt nhất đã
đánh giá. Với ngân sách 6.000 đánh giá và 80 voi, EHO chạy được 74 thế hệ; với GA
quần thể 80 và 2 elite, mỗi thế hệ đánh giá 78 cá thể.

## 38

## Python

Hình 3.8. Sơ đồ quy trình kiểm tra điều kiện dừng EHO.
Đoạn mã kiểm tra stop:
def get_stop_reason():
if stop_requested is not None and stop_requested():
return "CANCELLED"
if config.time_limit_seconds is not None and perf_counter() - start >=
config.time_limit_seconds:
return "TIME_LIMIT"
if config.max_evaluations is not None and evaluations >=
config.max_evaluations:
return "MAX_EVALUATIONS"
return None
3.4.4. Độ phức tạp tính toán
Gọi n là số thành phố, P = N_c · m là kích thước quần thể:
Bảng 3.4. Độ phức tạp tính toán của 3 thuật toán
Thuật toán Chi phí mỗi thế hệ Ghi chú
## GA

## 푂(푃·푛)
Chọn lọc, lai ghép OX và đột biến đều
tuyến tính theo n; đánh giá tour O(n)
## EHO
(Random-Key)

## 푂(푃·푛log푛)
Mỗi voi: cập nhật O(n), giải mã bằng
sắp xếp O(n log n), đánh giá O(n); tâm
clan O(m · n) mỗi clan
## D-EHO

## 푂(푃·푛+푁
## 푐
## ·푚
## 2
## ·푛)
Thêm Hamming medoid: m(m-1)/2 cặp,
mỗi cặp so n vị trí
Số lần gọi hàm mục tiêu của ba thuật toán là như nhau khi cùng ngân sách đánh giá,
nhưng khối lượng tính toán phụ khác nhau, nên cần báo cáo thêm thời gian chạy (xem
mục 4.6).
3.5. Nhận xét và giới hạn của EHO
3.5.1. Ưu điểm
- Giữ nguyên cấu trúc toán tử của EHO nguyên bản (3.1)-(3.4); không cần thiết kế lại
các phép toán phức tạp trên không gian hoán vị.
## 39


- Mọi vector thực đều giải mã ra một tour hợp lệ, nên không cần sửa lỗi hay kiểm tra
ràng buộc.
- Cài đặt đơn giản, ít tham số (α, β, số clan, số voi tách), chi phí mỗi thế hệ gần với
## GA.
- Hỗ trợ seed, giới hạn số đánh giá và thời gian, nên các lần chạy lặp lại được.
3.5.2. Hạn chế
- Tính địa phương kém của Random-Key: Thay đổi nhỏ của vài khóa có thể làm đổi
thứ tự nhiều thành phố, nên một bước dịch ngắn trong không gian thực có thể làm tour
thay đổi rất lớn. Thuật toán khó tinh chỉnh dần một tour tốt.
- Matriarch bị thay hẳn bằng β × tâm clan (3.2): Tour tốt nhất của clan không được giữ
lại trong quần thể; nghiệm tốt nhất chỉ nằm ở pbest. Vì vậy ở bộ 48 thành phố (seed
11), nghiệm tốt nhất toàn cục đạt 100.740 nhưng tour tốt nhất trong quần thể hiện tại
chỉ dao động từ 107.084 đến 109.422 ở các thế hệ sau.
- Tham số β gián tiếp: Với khóa trong miền chứa số dương và β > 0, tour của
matriarch không phụ thuộc β (xem 3.2.3).
- Thiếu toán tử giữ cạnh tốt: Khác GA (OX, đảo đoạn), EHO chỉ có nội suy tuyến tính
trên khóa, không có phép toán bảo toàn cạnh của tour.
- Đa dạng giảm nhanh: Voi thường bị kéo về matriarch ở mọi thế hệ; chỉ voi bị tách
(một voi mỗi clan) được làm mới.
- EHO nguyên bản được thiết kế cho tối ưu liên tục; kết quả trên TSP không cho phép
kết luận về EHO trên các bài toán liên tục. Chỉ hỗ trợ TSP đối xứng; heuristic không
bảo đảm tìm được nghiệm tối ưu toàn cục.
3.5.3. Khả năng áp dụng cho TSP
Cài đặt phù hợp với phạm vi đề tài: TSP đối xứng, ít nhất ba thành phố, ma trận hữu
hạn, không âm, đối xứng, đường chéo bằng 0. Cố định thành phố 0 ở đầu tour loại bỏ
các biểu diễn quay vòng tương đương. Để cải thiện chất lượng nghiệm, các hướng mở
rộng có thể thử nghiệm thêm gồm: dùng toán tử hoán vị cho bước cập nhật (3.1), bổ
sung tìm kiếm cục bộ ngắn, hoặc khởi tạo một phần clan bằng Nearest Neighbor.
3.6. Biến thể rời rạc D-EHO (phương án so sánh)
Bên cạnh phiên bản EHO nguyên bản kết hợp Random-Key, chương trình tích hợp
thêm biến thể rời rạc hóa D-EHO (
variant=“discrete”) làm phương án so sánh. D-EHO
thao tác trực tiếp trên không gian hoán vị với các điều chỉnh sau:
Bảng 3.5. Bảng so sánh Biến thể rời rạc D-EHO với EHO random-key
Thành phần EHO (Random-Key) D-EHO
## 40


Biểu diễn
Vector thực, giải mã bằng
argsort
Hoán vị (tuple), thành phố 0 đứng
đầu
Tâm clan Trung bình cộng (3.3)
Hamming medoid: tour có tổng
khoảng cách Hamming nhỏ nhất đến
các tour còn lại
Voi thường (3.1)
Nội suy tuyến tính về
matriarch
Guided-swap: hoán đổi có hướng tối
đa k = ⌊α·r·|diff|⌋ vị trí về phía
matriarch
Matriarch (3.2) Thay bằng β × tâm clan
Guided-swap về phía medoid với hệ
số β
Tách đàn (3.4) LB + r(UB - LB + 1) Thay bằng hoán vị ngẫu nhiên hợp lệ
Lưu nghiệm tốt
pbest toàn cục, không
chèn lại
Archive theo clan và global best,
khôi phục vào clan khi bị mất
Tham số mặc
định thí nghiệm
α = 0,5; β = 0,1 α = 0,7; β = 0,3
D-EHO không phải EHO nguyên bản: medoid thay cho trung bình, guided-swap thay
cho các phép cộng trừ vector, và archive theo clan là cơ chế bổ sung. Hamming
medoid xét vị trí thành phố chứ không xét độ giống nhau về cạnh của tour. Chi phí
tính medoid là O(m²n) mỗi clan mỗi thế hệ, làm D-EHO chậm hơn đáng kể (xem mục
## 4.6).



## 41


## CHƯƠNG 4. CÁC KẾT QUẢ THỰC NGHIỆM
4.1. Thiết kế thực nghiệm và bộ dữ liệu
Các thí nghiệm sử dụng 7 bộ dữ liệu ma trận khoảng cách giữa các thành phố (lưu
trong thư mục data/):
Bảng 4.1. Bộ dữ liệu sử dụng trong thực nghiệm TSP.
Tên file Số thành phố Vai trò trong thực nghiệm
03Cities-6.txt  3 Đánh giá GA theo quy mô bài toán và so sánh
## GA-EHO
04Cities-189.txt  4 Đánh giá GA theo quy mô bài toán và so sánh
## GA-EHO
06Cities-1248.txt  6 Đánh giá GA theo quy mô bài toán và so sánh
## GA-EHO
15Cities-1194.txt  15 So sánh các phép toán GA, thử tham số EHO,
đánh giá quy mô và so sánh GA-EHO
26Cities-937.txt  26 Thử khởi tạo Nearest Neighbor (NN), thử tham
số EHO, đánh giá quy mô và so sánh GA-EHO
42Cities-699.txt  42 Thử các phương pháp chọn lọc (selection),
đánh giá quy mô và so sánh GA-EHO
48Cities-33523.txt  48 Thử đột biến thích nghi/2-opt, đánh giá quy
mô và so sánh GA-EHO
Chi tiết cấu hình và số lượt chạy của từng nhóm notebook:
Bảng 4.2. Cấu hình và số lượt chạy của các nhóm thí nghiệm.
Notebook Cấu hình thiết lập chính  Số lượt chạy thực
tế
Experiment 1-2  15 thành phố; chạy lặp 5 lần với bộ số ngẫu
nhiên (seed) [11, 23, 37, 53, 71]; kích thước
quần thể 40; tối đa 2.000 lần đánh giá/lượt;
thay đổi lần lượt từng phép chọn lọc, lai
ghép hoặc đột biến
5 lượt cho mỗi cấu
hình được báo cáo
Experiment 3  Cả 7 bộ dữ liệu; dùng chung 5 seed trên;
quần thể 40; tỷ lệ đột biến 0,15; tối đa 4.000
35/35 lượt
## 42


lần đánh giá/lượt; chạy chế độ nhanh
## (QUICK)
Experiment 4  5 seed; thử khởi tạo NN (26 thành phố),
chọn lọc (42 thành phố), đột biến thích nghi
và 2-opt (48 thành phố)
5 lượt cho mỗi biến
thể có kết quả
(chưa triển khai
Mixed selection)
Experiment 5  Thuật toán EHO (Random-Key), cấu hình
nền: 4 clan × 20 voi, α = 0,5, β = 0,1, miền
[-5,12; 5,12], 1 voi tách mỗi clan,
preserve_global_best=False; 5 seed [11, 23,
37, 53, 71]; tối đa 4.000 lần đánh giá/lượt;
thử α (5 giá trị) và β (4 giá trị) trên 15 thành
phố, số clan (3 giá trị) và số voi tách (3 giá
trị) trên 26 thành phố
75/75 lượt (15 cấu
hình × 5 seed)
Experiment 6 So sánh EHO (Random-Key), D-EHO (đối
chứng) và GA trên cả 7 bộ dữ liệu × 5 seed;
cùng 6.000 lần đánh giá/lượt; GA: quần thể
80, tournament k=3, OX, inversion, lai ghép
0,9, đột biến 0,15, 2 elite; D-EHO: α = 0,7, β
## = 0,3
105/105 lượt (7 × 5
## × 3)
● Điều kiện dừng: Ở Experiment 3, mọi lượt chạy đều dừng khi dùng hết ngưỡng
tối đa 4.000 lần đánh giá (MAX_EVALUATIONS). Experiment 5 giới hạn
4.000 lần đánh giá/lượt, 75 lượt chạy; Experiment 6 cấp cùng ngân sách 6.000
lần đánh giá cho mỗi thuật toán, 105 lượt chạy. Notebook có giới hạn tổng 120
giây và 10 giây cho mỗi lượt; các lượt báo cáo dưới đây đều hoàn tất trong giới
hạn.
● Cách tính độ lệch chuẩn: Experiment 3 và 5-6 tính theo độ lệch chuẩn mẫu,
trong khi Experiment 1-2 dùng hàm numpy.std mặc định (tức độ lệch chuẩn
tổng thể). Do khác công thức tính, không nên so sánh trực tiếp chỉ số độ lệch
chuẩn giữa hai nhóm thí nghiệm này.
4.2. So sánh các phép toán selection, crossover và mutation của GA
Experiment 1-2 đánh giá từng cấu hình thuật toán GA trên cùng bộ dữ liệu 15 thành
phố qua 5 lượt chạy ngẫu nhiên (seed). Bảng dưới đây tổng hợp các chỉ số từ 5 kết quả
của mỗi biến thể (quãng đường càng nhỏ càng tốt):
## 43


Bảng 4.3. Kết quả so sánh các phép toán Selection, Crossover và Mutation của
## GA.
## Nhóm
phép
toán
Biến thể  Min Mean Median Max Độ lệch
chuẩn
Số lượt
chạy
## Selection Tournament  1354.0 1642.8 1725.0 1827.0 184.36 5
## Selection Rank 1366.0 1498.2 1504.0 1624.0 101.19 5
## Selection Roulette
wheel
## 1377.0 1492.6 1494.0 1678.0 106.77 5
Crossover OX 1354.0 1642.8 1725.0 1827.0 184.36 5
Crossover PMX 1348.0 1536.6 1549.0 1659.0 104.57 5
## Mutation Inversion 1354.0 1642.8 1725.0 1827.0 184.36 5
## Mutation Swap 1503.0 1743.6 1805.0 1927.0 162.50 5
## Mutation Insertion 1503.0 1674.6 1586.0 1928.0 163.58 5
## Mutation Scramble 1407.0 1666.6 1777.0 1846.0 188.35 5

Nhận xét theo từng nhóm (xét theo quãng đường trung bình):
- Chọn lọc (Selection): Roulette wheel cho kết quả tốt nhất (1492,6), bám sát là
Rank (1498,2); cả hai đều vượt trội so với Tournament (1642,8).
- Lai ghép (Crossover): PMX đạt kết quả tốt hơn OX (1536,6 so với 1642,8).
- Đột biến (Mutation): Inversion đạt mức thấp nhất (1642,8), tốt hơn cả ba
phương pháp còn lại là Scramble (1666,6), Insertion (1674,6) và Swap
## (1743,6).
- Lưu ý về số liệu: Kết quả trên chỉ phản ánh mẫu thử nhỏ (5 seed trên bộ 15
thành phố), chưa đủ cơ sở khẳng định một phép toán luôn tối ưu trên mọi bài
toán hay cấu hình khác. Trong bảng, cột Tốt nhất (Min) và Kém nhất (Max) ghi
nhận trực tiếp hai giá trị biên trong 5 lượt chạy; độ lệch chuẩn được tính theo
công thức tổng thể (do notebook dùng hàm numpy.std mặc định).
## 44



Hình 4.1. Đường hội tụ cấu hình mặc định (baseline)

Hình 4.2. Biểu đồ so sánh các phương pháp Selection
## 45



Hình 4.3. Biểu đồ so sánh các phương pháp Mutation
4.3. Ổn định của GA theo kích thước TSP
Experiment 3 đánh giá hiệu năng thuật toán trên cả 7 bộ dữ liệu, mỗi bộ chạy 5 lượt
ngẫu nhiên (seed) với giới hạn tối đa 4.000 lần đánh giá hàm mục tiêu/lượt. Bảng dưới
đây tổng hợp số liệu từ cell 29 (thời gian chạy là mức trung bình của một lần gọi thuật
toán):
Bảng 4.4. Đánh giá độ ổn định của GA theo kích thước bài toán TSP.
## Thành
phố
## Best
observe
d
## Mean Median Worst
Độ lệch
chuẩn
mẫu
## Evaluati
ons/run
## Runtime
trung
bình
## (giây)
## Runs
## 3 6 6,0 6,00 6 0,0 4.000 0,0375 5
## 4 189 189,0 189,0 189 0,0 4.000 0,0378 5
## 6 1248 1248,0 1248,0 1248 0,0 4.000 0,0441 5
## 15 1194 1200,2 1194,0 1225 13,86 4.000 0,0545 5
## 26 969 1046,0 1034,0 1186 82,85 4.000 0,0667 5
## 42 1102 1151,6 1133,0 1211 49,75 4.000 0,0753 5
## 48 51215 55404,6 55339,0 59638 3031,79 4.000 0,0953 5
## 46


● Nhóm bài toán nhỏ (3, 4 và 6 thành phố): Cả 5 lượt chạy đều cho kết quả giống
hệt nhau (độ lệch chuẩn = 0). Notebook xác nhận các mốc này chính là nghiệm
tối ưu toàn cục (đã kiểm chứng bằng phương pháp liệt kê).
● Nhóm bài toán lớn hơn (15 đến 48 thành phố): Cột Tốt nhất (Best observed) chỉ
phản ánh kết quả thấp nhất tìm được trong 5 lượt chạy, không khẳng định đó là
nghiệm tối ưu toàn cục.
● Độ ổn định và thời gian chạy: Kết quả có độ phân tán (biến động) lớn hơn ở
mức 26 và 48 thành phố so với các bộ nhỏ. Tuy nhiên, 7 mốc dữ liệu này chưa
đủ để kết luận quy luật tăng trưởng tổng quát của độ lệch chuẩn hay thời gian
chạy.



## 47





## 48


Hình 4.4. Tổng hợp biểu đồ phân phối kết quả và mức chênh lệch từng bộ dữ liệu

Hình 4.5. Biểu đồ tổng quan xu hướng
4.4. Các thử nghiệm cải tiến GA
Khác với các phần trước, Experiment 4 thử nghiệm từng cải tiến trên các bộ dữ liệu và
cấu hình riêng biệt thay vì dùng chung một chuẩn. Vì vậy, cần đọc kết quả độc lập
theo từng nhóm, không gộp chung để so sánh chéo.

4.4.1.Khởi tạo Nearest Neighbor (bộ 26 thành phố)
Bảng 4.5. Kết quả thử nghiệm phương pháp khởi tạo Nearest Neighbor.
Biến thể Best Mean Median Worst
Độ lệch
chuẩn
mẫu
## Runtime
trung bình
## (giây)
## Runs
Baseline ngẫu
nhiên
## 962,00 992,40 998,00 1005,00 17,42 0,1158 5
## Nearest
## Neighbor
initialization
## 961,00 961,00 961,00 961,00 0,00 0,1110 5
## 49



Nhận xét: Trên bộ 26 thành phố, khởi tạo NN giúp giảm quãng đường trung bình từ
992,40 xuống 961,00 và đạt kết quả đồng nhất ở cả 5 seed. Lưu ý không dùng số liệu
này để gộp chung với nhóm 48 thành phố.
4.4.2. Chọn lọc Tournament (bộ 42 thành phố)
Bảng 4.6. Kết quả thử nghiệm phương pháp chọn lọc Tournament.
Biến thể Best Mean Median Worst
Độ lệch
chuẩn
mẫu
## Runtime
trung bình
## (giây)
## Runs
## Tournament 876,00 906,60 888,00 985,00 44,59 0,1283 5
Trên tập dữ liệu 42 thành phố, thực nghiệm cố định Tournament Selection làm cấu
hình chọn lọc chuẩn (kế thừa từ Thí nghiệm 3 so với Rank và Roulette) nhằm giữ ổn
định biến nền khi đánh giá các toán tử tiếp theo, việc mở rộng sang cơ chế chọn lọc
kết hợp (Mixed Selection) được để ngỏ cho hướng phát triển trong tương lai.
4.4.3. Đột biến cố định và đột biến thích nghi - Adaptive mutation (bộ 48 thành
phố)
Bảng 4.7. Kết quả so sánh đột biến cố định và Adaptive Mutation.
Biến thể Best Mean Median Worst
Độ lệch
chuẩn
mẫu
## Runtime
trung bình
## (giây)
## Runs
## Mutation
cố định
## 0,15
## 40302,00 43279,00 44600,00 46230,00 2652,47 0,1713 5
## Adaptive
mutation
## 41180,00 42709,80 42458,00 43949,00 1155,87 0,1550 5
Nhận xét: Adaptive mutation cho độ ổn định cao hơn và giảm quãng đường trung bình
đi 569,20 (khoảng 1,32%). Tuy nhiên, kết quả tốt nhất (Best) của nó (41180) lại cao
hơn bản cố định (40302), cho thấy phương pháp này không vượt trội ở mọi seed.
## 50


4.4.4. Bật tìm kiếm cục bộ 2-opt (bộ 48 thành phố)
Bảng 4.8. Kết quả thử nghiệm bật/tắt tìm kiếm cục bộ 2-opt.
## Biến
thể
## Best Mean Median Worst
Độ lệch
chuẩn
mẫu
## Runtime
trung
bình
## (giây)
## Evaluatio
ns trung
bình
## Runs
## Không
dùng
## 2-opt
## 40302,0 43279,0 44600,0 46230,0 2652,47 0,1713 7640 5
## Có
dùng
## 2-opt
## 82513,0 90549,2 91742,0 99086,0 7079,05 0,0913 8000 5
Nhận xét: Dù rút ngắn 46,70% thời gian chạy, việc bật 2-opt khiến quãng đường trung
bình tăng vọt 109,22% so với bản gốc. Kết quả này chưa chứng minh được 2-opt giúp
cải thiện chất lượng nghiệm và cần rà soát lại nguyên nhân trước khi khuyến nghị sử
dụng.
4.4.5. Cấu hình kết hợp Best (All) (bộ 48 thành phố)
Bảng 4.9. Tổng hợp kết quả cấu hình kết hợp Best (All).
Biến thể
trên
dataset 48
thành phố
## Best Mean Median Worst
Độ lệch
chuẩn
mẫu
## Runtime
trung
bình
## (giây)
## Runs
## Baseline 40302,00 43279,00 44600,00 46230,00 2652,47 0,1713 5
## + Adaptive 41180,00 42709,80 42458,00 43949,00 1155,87 0,1550 5
## + 2-opt 82513,00 90549,20 91742,00 99086,00 7079,05 0,0913 5
Best (All) 37068,00 37443,80 37258,00 37890,00 413,33 0,0979 5
Nhận xét: Bảng tổng hợp và biểu đồ hội tụ này chỉ đối chiếu các cấu hình chạy trên
cùng bộ 48 thành phố (phần thử nghiệm NN trên bộ 26 thành phố đã được tách riêng).
Trong 5 seed đã chạy, cấu hình kết hợp Best (All) giảm quãng đường trung bình
## 51


13,48% so với Baseline, dù khi chạy riêng lẻ thì 2-opt lại làm giảm chất lượng
nghiệm.

Hình 4.6. Khởi tạo Nearest Neighbor
(26 thành phố)

Hình 4.7. So sánh Adaptive mutation
(48 thành phố)

Hình 4.8. So sánh bật 2-opt (48 thành
phố)

Hình 4.9. Biểu đồ hội tụ tổng hợp Best
(All) (48 thành phố)
4.5. Độ nhạy tham số EHO
Experiment 5 chạy 75/75 lượt cho EHO (Random-Key). Mỗi cấu hình được chạy lặp 5
seed (quãng đường càng nhỏ càng tốt). Nhóm α và β chạy trên bộ 15 thành phố, nhóm
số clan và số voi tách chạy trên bộ 26 thành phố.
Bảng 4.10. Kết quả độ nhạy tham số EHO: Alpha, Beta, số clan và Separation
## Count.

Thử nghiệm
Giá trị
cấu hình
## Runs Best Mean Median Worst
Độ lệch
chuẩn
mẫu
## 52


## Alpha (15
thành phố)




## 0,1 5 1733,0 1828,4 1797,0 1997,0 100,39
## 0,3 5 1641,0 1690,4 1691,0 1761,0 46,57
## 0,5 5 1522,0 1661,6 1715,0 1745,0 99,95
## 0,7 5 1460,0 1520,8 1464,0 1618,0 81,21
## 0,9 5 1386,0 1500,4 1507,0 1587,0 82,35
## Beta (15
thành phố)



## 0,1 5 1522,0 1661,6 1715,0 1745,0 99,95
## 0,3 5 1387,0 1501,2 1496,0 1709,0 127,24
## 0,5 5 1548,0 1619,4 1598,0 1712,0 64,25
## 0,7 5 1536,0 1612,2 1638,0 1692,0 71,33
Clan count,
tổng 80 (26
## TP)


2 clan ×
40 voi
## 5 1460,0 1681,4 1712,0 1896,0 185,00
4 clan ×
20 voi
## 5 1534,0 1633,0 1622,0 1789,0 106,53
8 clan ×
10 voi
## 5 1774,0 1828,8 1808,0 1883,0 47,03
## Separation
count/clan
## (26 TP)


## 0 5 1572,0 1720,8 1707,0 1867,0 119,00
## 1 5 1534,0 1633,0 1622,0 1789,0 106,53
## 2 5 1588,0 1668,4 1666,0 1746,0 71,05
(Hàng α = 0,5 và β = 0,1 là cùng một cấu hình nền, nên cùng kết quả; tương tự hàng 4 clan × 20 voi
và separation = 1.)
Kết quả nổi bật (xét theo quãng đường trung bình):
- Alpha (15 thành phố): Quãng đường trung bình giảm đều khi α tăng, từ 1828,4 (α =
0,1) xuống 1500,4 (α = 0,9). Chênh giữa α = 0,7 và 0,9 (khoảng 20) nhỏ hơn độ lệch
chuẩn (khoảng 80), nên không phân biệt được hai giá trị này. Giá trị mặc định 0,5
chưa phải tốt nhất trên bộ này.
## 53


- Beta (15 thành phố): β = 0,3 cho trung bình thấp nhất (1501,2). Không có xu hướng
đơn điệu theo β (0,5 và 0,7 đều khoảng 1610 đến 1620). Vì tour của matriarch không
phụ thuộc β (xem 3.2.3), ảnh hưởng của β chỉ đi qua thang đo của vector, nên các khác
biệt này dễ chịu ảnh hưởng của nhiễu 5 seed.
- Số clan (26 thành phố): Với tổng quần thể 80, 4 clan × 20 voi cho trung bình tốt
nhất (1633,0). Cấu hình 8 clan × 10 voi kém nhất (1828,8), còn 2 clan cho trung bình
1681,4 nhưng best thấp nhất (1460,0) và độ lệch chuẩn lớn nhất (185,0).
- Separation (26 thành phố): Tách 1 voi mỗi clan cho trung bình tốt nhất (1633,0),
tốt hơn không tách (1720,8) và tách 2 voi (1668,4).
- Phạm vi diễn giải: Các nhận xét chỉ phản ánh bộ dữ liệu, 5 seed và 4.000 lần đánh
giá của thí nghiệm. Nhiều chênh lệch nằm trong khoảng một độ lệch chuẩn nên chưa
đủ cơ sở kết luận bộ tham số tối ưu cho mọi bài toán.

Hình 4.10. Biểu đồ thử nghiệm tham
số Alpha (15 thành phố)

Hình 4.11. Biểu đồ thử nghiệm tham
số Beta (15 thành phố)

Hình 4.12. Biểu đồ thử nghiệm Số clan
(26 thành phố)

Hình 4.13. Biểu đồ thử nghiệm
Separation count (26 thành phố)
4.6. So sánh GA và EHO
## 54


Experiment 6 so sánh EHO (Random-Key), D-EHO (đối chứng) và GA trên 7 bộ dữ
liệu, mỗi bộ chạy 5 seed, cùng giới hạn 6.000 lần đánh giá/lượt (105 lượt chạy).
Bảng 4.11. So sánh hiệu năng thuật toán EHO và GA.
## Dataset
## EHO
runs
## EHO
best
## EHO
mean
## EHO
median
## EHO
worst
## EHO
std
## GA
runs
## GA
best
## GA
mean
## GA
median
## GA
worst
## GA
std
03Cities-
## 6
## 5 6,0 6,0 6,0 6,0 0,0 5 6,0 6,0 6,0 6,0 0,0
04Cities-
## 189
## 5 189,0 189,0 189,0 189,0 0,0 5 189,0 189,0 189,0 189,0 0,0
06Cities-
## 1248
## 5 1248,0 1248,0 1248,0 1248,0 0,0 5 1248,0 1248,0 1248,0 1248,0 0,0
15Cities-
## 1194
## 5 1516,0 1647,8 1673,0 1745,0 93,96 5 1194,0 1200,2 1194,0 1225,0 13,86
26Cities-
## 937
## 5 1433,0 1597,2 1602,0 1789,0 131,07 5 960,0 1056,4 1045,0 1148,0 72,84
42Cities-
## 699
## 5 1822,0 1882,6 1857,0 2014,0 75,67 5 1137,0 1166,2 1163,0 1202,0 26,28
48Cities-
## 33523
5 88520,0 97304,2 96688,0 104894,0 6115,4 5 47650,0 54194,4 54959,0 57933,0 3861,5
Nhận xét:
- Nhóm bài toán nhỏ (3, 4, 6 thành phố): Cả hai thuật toán đạt cùng mức kết quả qua 5
seed (độ lệch chuẩn bằng 0).
- Nhóm bài toán lớn hơn (15 đến 48 thành phố): GA cho trung bình và best thấp hơn
rõ rệt. Ở 48 thành phố, GA trung bình 54.194,4 so với EHO 97.304,2 (EHO dài hơn
khoảng 1,8 lần); ở 42 thành phố là 1166,2 so với 1882,6 (khoảng 1,6 lần).
- Mức tham chiếu: Tour Nearest Neighbor tốt nhất ở bộ 48 thành phố khoảng 37.928;
trung bình 6.000 tour ngẫu nhiên khoảng 157.703. Vậy EHO tốt hơn nhiều so với tìm
ngẫu nhiên nhưng còn cách xa GA.
- Giải thích: Nguyên nhân chính là sự không phù hợp giữa EHO nguyên bản (thiết kế
cho tối ưu liên tục) và TSP: tính địa phương kém của Random-Key, matriarch bị thay
bằng β × tâm clan nên quần thể không giữ được tour tốt nhất (xem 3.5.2), thiếu toán tử
giữ cạnh tốt như OX hay đảo đoạn, và đa dạng giảm nhanh. Điều này phù hợp với
định lý No Free Lunch (Wolpert và Macready, 1997): không có thuật toán nào tốt nhất
cho mọi bài toán.
## 55


- Phạm vi diễn giải: Kết quả đối chiếu hai cấu hình cụ thể với cùng 6.000 lần đánh giá,
5 seed; chưa đủ cơ sở khẳng định EHO luôn kém hơn GA với mọi bộ tham số khác.
Bảng 4.12. Đối chiếu EHO (Random-Key), D-EHO và GA: quãng đường trung
bình và thời gian chạy trung bình mỗi lượt (giây).
## Dataset
## EHO
mean
## D-EHO
mean
GA mean
## EHO
time (s)
## D-EHO
time (s)
## GA
time (s)
03Cities-6 6,0 6,0 6,0 0,024 0,222 0,039
04Cities-189 189,0 189,0 189,0 0,033 0,221 0,040
06Cities-1248 1248,0 1248,0 1248,0 0,030 0,279 0,044
15Cities-1194 1647,8 1668,8 1200,2 0,059 0,357 0,055
26Cities-937 1597,2 1672,8 1056,4 0,069 0,467 0,070
42Cities-699 1882,6 2015,2 1166,2 0,101 0,616 0,091
48Cities-33523 97304,2 103202,6 54194,4 0,157 0,659 0,105
- EHO (Random-Key) có thời gian chạy gần tương đương GA (khoảng 0,6 đến 1,5
lần). D-EHO chậm hơn GA khoảng 6 lần ở 48 thành phố, do chi phí tính Hamming
medoid O(m²n) mỗi clan mỗi thế hệ và các bước guided-swap.
- Về chất lượng, EHO Random-Key tốt hơn D-EHO trên mọi bộ từ 15 đến 48 thành
phố, nhưng cả hai đều kém GA.
Bảng 4.13. Thí nghiệm bổ sung: Ảnh hưởng của kích thước bài toán n (6.000 lần
đánh giá, 3 seed 11, 23, 37).
n EHO mean
## D-EHO
mean
GA mean
EHO time
## (s)
## D-EHO
time (s)
GA time
## (s)
## 26 1531,7 1676,7 1009,7 0,068 0,382 0,089
## 48 94979,7 103779,3 56133,0 0,126 0,722 0,107
## 100 (tự
sinh,
seed=1)
## 41822,7 39342,0 26835,0 0,277 1,303 0,181
## 56


## 200 (tự
sinh,
seed=1)
## 94122,0 86070,3 62576,0 0,646 2,143 0,368
Xu hướng chung: GA luôn tốt nhất; thời gian chạy của EHO (Random-Key) tăng gần
tuyến tính theo n tương tự GA, còn D-EHO chậm hơn do chi phí tính medoid. Ở n =
100 và 200 (dữ liệu ma trận khoảng cách tự sinh từ tọa độ ngẫu nhiên), D-EHO cho
kết quả tốt hơn EHO Random-Key (39.342 so với 41.823 và 86.070 so với 94.122),
ngược với các bộ n ≤ 48; cần chạy thêm nhiều seed để kiểm chứng sâu hơn.

Hình 4.14. Biểu đồ đường hội tụ EHO (Random-Key), D-EHO và GA (bộ 48 thành
phố, seed 11).
Nhận xét biểu đồ hội tụ: EHO (Random-Key) giảm chậm và dừng cải thiện sau
khoảng 3.700 lần đánh giá (100.740), D-EHO dừng sớm hơn nữa (khoảng 1.500 lần,
đạt 104.397), trong khi GA tiếp tục giảm ổn định đến hết ngân sách 6.000 lần đánh giá
## (57.933).

## 57


## CHƯƠNG 5. KẾT LUẬN
5.1. Các kết quả đạt được
Đồ án đã nghiên cứu, thiết kế và triển khai hoàn chỉnh hệ thống giải bài toán Người du
lịch (Traveling Salesman Problem - TSP) bằng hai thuật toán metaheuristic kèm theo
giao diện trực quan và bộ công cụ thực nghiệm.
5.1.1.  Cài đặt thuật toán Genetic Algorithm (GA)
Hệ thống xây dựng đầy đủ quy trình tiến hóa cho không gian hoán vị với nhiều biến
thể toán tử linh hoạt:
- Khởi tạo quần thể (3 phương pháp): Random, Nearest-Neighbor và Mixed.
- Chọn lọc (3 phương pháp): Tournament Selection, Rank Selection và Roulette
## Wheel Selection.
- Lai ghép (2 phương pháp): Order Crossover (OX) và Partially Mapped Crossover
## (PMX).
- Đột biến (4 phương pháp): Inversion, Swap, Insertion và Scramble.
- Cơ chế tối ưu bổ trợ: Tích hợp Elitism, lưu trữ lời giải tốt nhất toàn cục (Global Best
Archive), đột biến thích nghi (Adaptive Mutation) và tìm kiếm cục bộ giới hạn
(Bounded 2-opt Local Search).
- Điều kiện dừng đa dạng: Hỗ trợ dừng theo số thế hệ (generations), số lần đánh giá
hàm mục tiêu (max_evaluations), giới hạn thời gian (time_limit) hoặc ngưỡng hội tụ
## (stagnation)
5.1.2. Cài đặt thuật toán Elephant Herding Optimization (EHO)
Thuật toán EHO nguyên bản được cài đặt kết hợp mã hóa Random-Key để giải bài
toán TSP:
- Mã hóa Random-Key: Mỗi voi là vector thực trong [LB, UB]; tour được giải mã
bằng argsort với thành phố 0 cố định ở đầu, nên mọi cá thể đều hợp lệ.
- Các toán tử chuẩn của EHO: Cập nhật voi thường (3.1), cập nhật matriarch (3.2),
tâm clan bằng trung bình cộng (3.3) và tách đàn (3.4); lưu nghiệm tốt nhất toàn cục ở
biến riêng pbest.
- Biến thể đối chứng D-EHO: Giữ guided-swap, Hamming medoid và archive theo
clan để so sánh chất lượng nghiệm và thời gian chạy với phiên bản Random-Key.
- Tùy chọn mở rộng: Cơ chế bảo tồn nghiệm toàn cục
preserve_global_best
## (mặc
định tắt).
5.1.3. Xây dựng giao diện đồ họa (GUI) và công cụ thực nghiệm
## 58


Đồ án cung cấp bộ công cụ đầy đủ phục vụ việc chạy thử nghiệm, trực quan hóa và
phân tích dữ liệu:
- Giao diện Tkinter (ga_eho_tsp.gui): Cho phép chọn bộ dữ liệu TSP, tùy chỉnh bộ
tham số cho từng thuật toán, theo dõi tiến trình tối ưu và xuất kết quả (JSON, CSV,
PNG) trực tiếp.
- Giao diện dòng lệnh (CLI) & Jupyter Notebooks: Hỗ trợ kiểm tra tính hợp lệ của ma
trận dữ liệu, chạy benchmark hàng loạt và phân tích chi tiết quá trình tiến hóa.


Hình 5.1. Giao diện chính của ứng dụng
## 59



Hình 5.2. Kết quả tìm tuyến đường của thuật toán Genetic Algorithm (GA) trên bộ
dữ liệu
15Cities-1194.txt

Hình 5.3. Đồ thị hội tụ của thuật toán Genetic Algorithm (GA) trên bộ dữ liệu
15Cities-1194.txt
## 60



Hình 5.4. Kết quả chạy thuật toán Elephant Herding Optimization (EHO) trên bộ
dữ liệu
15Cities-1194.txt

Hình 5.5. Đồ thị hội tụ của thuật toán Elephant Herding Optimization (EHO) trên
bộ dữ liệu
15Cities-1194.txt
5.2. Những hạn chế và hướng phát triển
5.2.1. Những hạn chế
## 61


- Phạm vi mô hình: Implementation hiện hướng đến Symmetric TSP với ma trận đối
xứng. GA và EHO đều là thuật toán heuristic, nên không bảo đảm tìm được nghiệm
tối ưu toàn cục.
- Dữ liệu và nghiệm tham chiếu: Bộ dữ liệu đi kèm có kích thước từ 3 đến 48 thành
phố. Các trường hợp nhỏ có thể kiểm tra bằng liệt kê nghiệm; với các bài lớn chưa xác
minh known optimum. Tên file dataset không được xem là chứng minh optimum.
- Đánh giá thực nghiệm: Benchmark dùng 5 seed và một cấu hình cho mỗi thuật
toán.
- Giới hạn của EHO trên TSP: EHO nguyên bản (thiết kế cho tối ưu liên tục) cho
kết quả kém hơn GA trên các bộ từ 15 thành phố trở lên. Nguyên nhân gồm tính địa
phương kém của Random-Key, matriarch bị thay bằng β × tâm clan và thiếu toán tử
giữ cạnh tốt (xem 3.5.2).
- Chi phí tìm kiếm cục bộ: 2-opt có thể tiêu thụ một phần đáng kể evaluation budget,
làm giảm số thế hệ GA có thể chạy. Cần cân bằng ngân sách local search với ngân
sách tạo thế hệ.
- Điều chỉnh tham số: Các sweep α, β, số clan, số voi tách mới chạy 5 seed, nhiều
chênh lệch nằm trong khoảng một độ lệch chuẩn; β chỉ ảnh hưởng gián tiếp với
Random-Key.
- Đối chứng bên ngoài: Đồ án chưa báo cáo so sánh với solver tối ưu/chuyên dụng
như OR-Tools hoặc Concorde trên bộ benchmark có nghiệm tham chiếu đáng tin cậy.
5.2.2. Hướng phát triển
- Mở rộng mô hình: Bổ sung Asymmetric TSP, TSP with Time Windows hoặc
Multiple TSP; mỗi mở rộng cần định nghĩa lại ràng buộc, objective và kiểm thử toán
tử tương ứng.
- Cải tiến EHO chuyên biệt cho TSP: Thử dùng toán tử hoán vị (như OX) cho bước
(3.1), thêm tìm kiếm cục bộ ngắn (2-opt hoặc đảo đoạn) cho matriarch hoặc voi, khởi
tạo một phần clan bằng Nearest Neighbor, hoặc bật
preserve_global_best
; mỗi cải
tiến cần thí nghiệm riêng với cùng ngân sách để so sánh công bằng với GA.
- Mô hình lai và tối ưu chi phí: Nghiên cứu mô hình lai GA-EHO như một hướng
phát triển riêng; thử thêm 3-opt hoặc Lin-Kernighan; tối ưu chi phí tính toán (ví dụ
tính medoid bằng numpy hoặc bỏ kiểm tra trong vòng lặp nóng của D-EHO).
- Thực nghiệm nâng cao: Tăng số seed; chạy thêm các instance TSPLIB có optimum
tham chiếu; so sánh với solver khác trong cùng giới hạn thời gian hoặc số lần đánh
giá; báo cáo thêm độ phân tán, convergence và thời gian chạy theo kích thước bài
toán.
## 62


- Công cụ hỗ trợ: Cải thiện trực quan hóa tiến trình tiến hóa, bổ sung tự động hiệu
chỉnh tham số bằng Bayesian Optimization và xây dựng giao diện web nếu phạm vi
triển khai yêu cầu.



## 63


## TÀI LIỆU THAM KHẢO
Applegate, D. L., Bixby, R. E., Chvátal, V., & Cook, W. J. (2006). The traveling
salesman problem: A computational study. Princeton University Press.
https://press.princeton.edu/books/ebook/9781400841103/the-traveling-salesman-probl
em-0
Dantzig, G. B., Fulkerson, D. R., & Johnson, S. M. (1954). Solution of a large-scale
traveling-salesman problem. Operations Research, 2(4), 393-410.
https://doi.org/10.1287/opre.2.4.393
Goldberg, D. E. (1989). Genetic algorithms in search, optimization, and machine
learning. Addison-Wesley.
https://books.google.com/books?vid=ISBN9780201157673
Google OR-Tools. (n.d.). Traveling salesperson problem.
https://developers.google.com/optimization/routing/tsp
Holland, J. H. (1975). Adaptation in natural and artificial systems. University of
Michigan Press. https://books.google.com/books?id=JE5RAAAAMAAJ
Matplotlib Development Team. (n.d.). Matplotlib documentation.
https://matplotlib.org/stable/
Oliver, I. M., Smith, D. J., & Holland, J. R. C. (1987). A study of permutation
crossover operators on the traveling salesman problem. In Proceedings of the second
international conference on genetic algorithms (pp. 224-230).
https://scispace.com/papers/a-study-of-permutation-crossover-operators-on-the-traveli
ng-1trgqpnkfa
Project Jupyter. (n.d.). Jupyter Notebook documentation.
https://docs.jupyter.org/en/latest/
pytest contributors. (n.d.). pytest documentation. https://docs.pytest.org/en/stable/
Python Packaging Authority. (n.d.). Packaging Python projects. Python Packaging
User Guide. https://packaging.python.org/en/latest/tutorials/packaging-projects/
Python Software Foundation. (n.d.-a). random: Generate pseudo-random numbers.
Python documentation. https://docs.python.org/3/library/random.html
Python Software Foundation. (n.d.-b). tkinter: Python interface to Tcl/Tk. Python
documentation. https://docs.python.org/3/library/tkinter.html
Reinelt, G. (1991). TSPLIB: A traveling salesman problem library. ORSA Journal on
Computing, 3(4), 376-384. https://doi.org/10.1287/ijoc.3.4.376
## 64


Slowik, A. (Ed.). (2020). Swarm intelligence algorithms: A tutorial. CRC Press.
https://www.routledge.com/search?kw=Swarm%20Intelligence%20Algorithms%20A
%20Tutorial
Stützle, T. (1998). Local search algorithms for combinatorial problems [Doctoral
dissertation, Darmstadt University of Technology]. TUprints.
https://tuprints.ulb.tu-darmstadt.de/
Wang, G.-G., Deb, S., & dos Santos Coelho, L. (2015). Elephant herding optimization.
In 2015 3rd International Symposium on Computational and Business Intelligence
(ISCBI). https://doi.org/10.1109/ISCBI.2015.8
Wang, G.-G., Deb, S., Gao, X.-Z., & dos Santos Coelho, L. (2016). A new
metaheuristic optimisation algorithm motivated by elephant herding behaviour.
International Journal of Bio-Inspired Computation, 8(6), 394-409.
https://doi.org/10.1504/IJBIC.2016.081335
Whitley, D., Starkweather, T., & Fuquay, D. (1989). Scheduling problems and
traveling salesmen: The genetic edge recombination operator. In Proceedings of the
third international conference on genetic algorithms.
https://dblp.org/rec/conf/icga/WhitleySF89.html
Wolpert, D. H., & Macready, W. G. (1997). No free lunch theorems for optimization.
IEEE Transactions on Evolutionary Computation, 1(1), 67-82.
https://doi.org/10.1109/4235.585893



## 65

## None
## None
## None
## Shell

## PHỤ LỤC
Link GitHub: https://github.com/datweb07/ga-eho-tsp
Hướng dẫn cài đặt/sử dụng chương trình:
- Yêu cầu môi trường
Thành phần Phiên bản
Python 3.11 trở lên
Hệ điều hành Windows 10/11, macOS, Linux
RAM Tối thiểu 4GB
- Cài đặt môi trường
Từ thư mục gốc repository, thực hiện các bước sau:
Bước 1: Tạo virtual environment
python --version          # Kiểm tra Python >= 3.11
python -m venv .venv
Bước 2: Kích hoạt môi trường
Trên Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
Nếu PowerShell báo lỗi execution policy:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\.venv\Scripts\Activate.ps1
Trên macOS/Linux:
source .venv/bin/activate
Bước 3: Cài đặt thư viện
## 66

## None
## None
## None
## None
## None
## None
## None

python -m pip install -r requirements.txt
Bước 4: Cài đặt package ở chế độ editable (cần thiết để chạy notebook)
python -m pip install -e .
Bước 5: Xử lý encoding trên Windows (nếu cần)
Nếu terminal Windows hiển thị lỗi ký tự tiếng Việt hoặc mũi tên, thiết lập encoding
cho phiên làm việc:
$env:PYTHONIOENCODING = "utf-8"
- Kiểm tra cài đặt
Chạy lệnh compile để kiểm tra toàn bộ source:
python -m compileall -q src
Kiểm tra tất cả bộ dữ liệu:
python -m ga_eho_tsp.cli validate
Lệnh này sẽ kiểm tra tất cả file trong thư mục data/, in ra thông báo hợp lệ cho từng
ma trận (tên bài, số thành phố, tính đối xứng, đường chéo 0, giá trị hữu hạn).
- Chạy giao diện GUI
python -m ga_eho_tsp.gui
Hoặc sử dụng script Demo:
python Demo.py
Giao diện cho phép:
- Chọn bộ dữ liệu từ danh sách
- Điều chỉnh các tham số GA (population, generations, mutation rate, v.v.)
## 67


- Chọn selection/crossover/mutation method
- Chạy GA và xem tiến trình real-time
- Xem kết quả: distance, tour, đồ thị hội tụ
Phân công nhiệm vụ
Thành viên Nhiệm vụ
## Trương
## Thành Đạt
Khởi tạo repository, tổ chức cấu trúc thư mục, dữ liệu.
Xây dựng lõi thuật toán Di truyền (GA) kèm CLI.
Phát triển giao diện người dùng (Tkinter GUI) tích hợp biểu đồ
trực quan hóa Matplotlib và xử lý đa luồng (worker threads).
Xây dựng, hiệu chỉnh và sửa lỗi hệ thống thực nghiệm
(Notebooks 1-4 và toàn bộ các revised notebooks).
Tổng hợp, cập nhật và hoàn thiện tài liệu báo cáo Chương 2.
## Nguyễn Tấn
## Khiêm
Cài đặt bộ giải Solver cốt lõi thuật toán EHO rời rạc theo hoán vị
cho bài toán TSP (discrete permutation TSP solver) và tài liệu đi
kèm.
Cải tiến cơ chế lưu giữ cá thể tốt nhất trong từng đàn (clan best
preservation) của EHO rời rạc.
Cập nhật thực nghiệm Notebook 4 và bổ sung nội dung báo cáo
dự án cho GA và EHO.
Tổng hợp, cập nhật và hoàn thiện tài liệu báo cáo Chương 3.
## Nguyễn
## Phương Chinh
Nghiên cứu và viết tài liệu phân tích thích nghi thuật toán EHO
rời rạc cho bài toán TSP.
Cài đặt toán tử cập nhật vị trí cá thể trong đàn (clan updating
operators) kèm unit tests.
Cài đặt toán tử tách đàn cho các cá thể voi kém nhất (separating
operator) kèm unit tests.
Xây dựng bộ kiểm thử tính đúng đắn, tính tuân thủ cấu trúc
(contract compliance) và khả năng tái lập kết quả (reproducibility)
cho EHO.
Tổng hợp, cập nhật và hoàn thiện tài liệu báo cáo Chương 1.
## Lại Thành Đạt
Tích hợp thuật toán EHO vào giao diện GUI (thiết kế form cấu
hình tham số EHO và đăng ký solver vào GUI controller).
Xây dựng các notebook thực nghiệm EHO phục vụ phân tích độ
nhạy tham số và so sánh hiệu năng với GA.
Kiểm tra tính hợp lệ (validate) của các notebook EHO, xử lý
trường hợp dữ liệu chạy batch chưa hoàn tất và sửa lỗi hội tụ tại
Notebook 6. Hoàn thiện tài liệu báo cáo Chương 4,5.

## 68