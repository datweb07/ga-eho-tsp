# BÁO CÁO KIỂM TRA & HƯỚNG DẪN SỬA CHI TIẾT (`AI FINAL PROJECT.pdf`)

> **Kết luận tổng thể:** **CHƯA ĐẠT ĐỂ NỘP NGAY.**
> Báo cáo có cấu trúc tốt, bám sát mã nguồn mới nhất (GA + Random-Key EHO + biến thể đối chứng D-EHO + GUI mới nhất ở Chương 5), và đa số số liệu chất lượng nghiệm (Best/Mean/Median/Worst/Std) khớp với 5 notebook. Tuy nhiên, báo cáo vẫn còn **10 lỗi bắt buộc sửa** (sai sơ đồ minh họa OX, chồng chữ ở sơ đồ điều kiện dừng GA, sơ đồ kiến trúc quá mờ không đọc được, tính sai ví dụ số EHO, ảnh hội tụ Hình 4.14 không lấy từ notebook dẫn đến đọc sai mốc, lệch số liệu runtime ở Experiment 4 & 6, sai lệnh CLI ở Phụ lục, sai số trang toàn bộ Danh sách hình ảnh) và **8 điểm nên sửa** để hoàn thiện.

---

## PHẦN 1. CÁC LỖI BẮT BUỘC SỬA (ƯU TIÊN CAO)

---

### 1. [Sơ đồ + Nội dung] Sai đoạn cắt trong ví dụ & Hình 2.5 — Order Crossover (OX)

- **Vị trí:** Chương 2, Mục `2.2.4 a) Order Crossover - OX`, **Trang 16** (chú thích dưới bảng ví dụ OX) và **Trang 17** (`Hình 2.5 - Minh họa toán tử Order Crossover (OX)`).
- **Vấn đề:**
  1. Ở **Trang 16**, dòng chú thích ghi `(Đoạn giữ lại từ Cha 1: vị trí 1-2, điền từ Cha 2 theo thứ tự vòng)`. Trên bảng chỉ số `0 1 2 3 4 5 6`, đoạn giữ lại là `[2, 3]` nằm ở **chỉ số 2–3 của route** (chỉ là vị trí 1–2 nếu đếm trên `tail` bỏ thành phố `0`). Ghi `vị trí 1-2` không giải thích dễ gây hiểu nhầm.
  2. Trong **Hình 2.5 (Trang 17)**, hai vạch cắt `|` và màu hồng lại bao **4 ô (`2, 3, 4, 5`)** (chỉ số 2 đến 5), nhưng hàng `Con 1` bên trong hai vạch cắt lại là **`2, 3, 5, 4`** — mâu thuẫn với nguyên tắc OX (đoạn giữa hai vạch cắt của `Con 1` bắt buộc phải giống hệt `Cha 1`). Thực tế, chạy đúng hàm `order_crossover` trong `src/ga_eho_tsp/algorithms/ga/crossover.py` với `Cha 1 = (0, 1, 2, 3, 4, 5, 6)`, `Cha 2 = (0, 4, 1, 6, 2, 5, 3)` và đoạn cắt `left=1, right=3` trên `tail` (tức **chỉ số 2–3 trên route: `[2, 3]`**) sẽ cho đúng `Con 1 = (0, 6, 2, 3, 5, 4, 1)`.

- **Cách sửa nội dung (Trang 16):**
  - **Đoạn cũ:**
    > `(Đoạn giữ lại từ Cha 1: vị trí 1-2, điền từ Cha 2 theo thứ tự vòng)`
  - **Sửa thành:**
    > `(Đoạn giữ lại từ Cha 1: chỉ số 2–3 trên route [2, 3] — tương ứng vị trí 1–2 trên tail; các vị trí còn lại điền từ Cha 2 theo thứ tự vòng bắt đầu sau vị trí 3)`

- **Cách sửa sơ đồ Hình 2.5 (Trang 17) — Code Draw.io XML:**
  Mở [app.diagrams.net](https://app.diagrams.net/) → `Arrange` → `Insert` → `Advanced` → `XML...` (hoặc lưu thành file `.drawio` rồi mở) và xuất PNG/SVG độ phân giải cao (Scale 200%–300%) thay cho Hình 2.5:

```xml
<mxfile host="app.diagrams.net">
  <diagram id="ox-fixed" name="Hình 2.5 - Order Crossover (OX)">
    <mxGraphModel dx="980" dy="540" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="900" pageHeight="420" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <!-- Row 0: Index -->
        <mxCell id="r0" value="Index" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;verticalAlign=top;fontSize=12;fontStyle=1;fontColor=#7a3b4e;" vertex="1" parent="1">
          <mxGeometry x="30" y="20" width="840" height="72" as="geometry" />
        </mxCell>
        <mxCell id="i0" value="0" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f8d7e0;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="50" y="48" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="i1" value="1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f8d7e0;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="155" y="48" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="ib1" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="255" y="48" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="i2" value="2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f48fb1;strokeColor=#ad1457;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="285" y="48" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="i3" value="3" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f48fb1;strokeColor=#ad1457;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="390" y="48" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="ib2" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="490" y="48" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="i4" value="4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f8d7e0;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="520" y="48" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="i5" value="5" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f8d7e0;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="625" y="48" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="i6" value="6" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f8d7e0;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="730" y="48" width="90" height="32" as="geometry" /></mxCell>

        <!-- Row 1: Cha 1 -->
        <mxCell id="r1" value="Cha 1 (giữ đoạn [2, 3])" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;verticalAlign=top;fontSize=12;fontStyle=1;fontColor=#7a3b4e;" vertex="1" parent="1">
          <mxGeometry x="30" y="106" width="840" height="72" as="geometry" />
        </mxCell>
        <mxCell id="p1_0" value="0" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="50" y="134" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p1_1" value="1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="155" y="134" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p1b1" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="255" y="134" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="p1_2" value="2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f48fb1;strokeColor=#ad1457;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="285" y="134" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p1_3" value="3" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f48fb1;strokeColor=#ad1457;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="390" y="134" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p1b2" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="490" y="134" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="p1_4" value="4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="520" y="134" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p1_5" value="5" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="625" y="134" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p1_6" value="6" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="730" y="134" width="90" height="32" as="geometry" /></mxCell>

        <!-- Row 2: Cha 2 -->
        <mxCell id="r2" value="Cha 2 (duyệt vòng từ sau vị trí 3: 2, 5, 3, 4, 1, 6 → bỏ 2, 3 → còn 5, 4, 1, 6)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;verticalAlign=top;fontSize=12;fontStyle=1;fontColor=#7a3b4e;" vertex="1" parent="1">
          <mxGeometry x="30" y="192" width="840" height="72" as="geometry" />
        </mxCell>
        <mxCell id="p2_0" value="0" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="50" y="220" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p2_1" value="4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;" vertex="1" parent="1"><mxGeometry x="155" y="220" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p2b1" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="255" y="220" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="p2_2" value="1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;" vertex="1" parent="1"><mxGeometry x="285" y="220" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p2_3" value="6" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;" vertex="1" parent="1"><mxGeometry x="390" y="220" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p2b2" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="490" y="220" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="p2_4" value="2 (bỏ)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#eeeeee;strokeColor=#bdbdbd;fontSize=11;fontColor=#757575;" vertex="1" parent="1"><mxGeometry x="520" y="220" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p2_5" value="5" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;" vertex="1" parent="1"><mxGeometry x="625" y="220" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="p2_6" value="3 (bỏ)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#eeeeee;strokeColor=#bdbdbd;fontSize=11;fontColor=#757575;" vertex="1" parent="1"><mxGeometry x="730" y="220" width="90" height="32" as="geometry" /></mxCell>

        <!-- Arrow -->
        <mxCell id="arr" style="edgeStyle=none;html=1;strokeWidth=2;strokeColor=#333333;endArrow=classic;" edge="1" parent="1" source="r2" target="r3">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Row 3: Con 1 -->
        <mxCell id="r3" value="Con 1 (điền 5, 4, 1, 6 vào các vị trí 4, 5, 6, 1)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;verticalAlign=top;fontSize=12;fontStyle=1;fontColor=#7a3b4e;" vertex="1" parent="1">
          <mxGeometry x="30" y="294" width="840" height="72" as="geometry" />
        </mxCell>
        <mxCell id="c1_0" value="0" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#d88fa3;fontSize=12;" vertex="1" parent="1"><mxGeometry x="50" y="322" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="c1_1" value="6" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="155" y="322" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="c1b1" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="255" y="322" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="c1_2" value="2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f48fb1;strokeColor=#ad1457;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="285" y="322" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="c1_3" value="3" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f48fb1;strokeColor=#ad1457;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="390" y="322" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="c1b2" value="|" style="text;html=1;align=center;verticalAlign=middle;fontSize=18;fontStyle=1;fontColor=#c2185b;" vertex="1" parent="1"><mxGeometry x="490" y="322" width="20" height="32" as="geometry" /></mxCell>
        <mxCell id="c1_4" value="5" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="520" y="322" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="c1_5" value="4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="625" y="322" width="90" height="32" as="geometry" /></mxCell>
        <mxCell id="c1_6" value="1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#64b5f6;fontSize=12;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="730" y="322" width="90" height="32" as="geometry" /></mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

### 2. [Sơ đồ] Chữ bị chồng đè không đọc được trong Hình 2.8 (`Sơ đồ điều kiện dừng GA`)

- **Vị trí:** Chương 2, Mục `2.2.7`, **Trang 22** (`Hình 2.8. Sơ đồ điều kiện dừng GA.`).
- **Vấn đề:** Hai nhãn điều kiện trên mũi tên bị đè lên nhau thành `evaluations >= max_eviteration >= cap`.
- **Cách sửa — Code Draw.io XML thay thế Hình 2.8:**

```xml
<mxfile host="app.diagrams.net">
  <diagram id="ga-stop-fixed" name="Hình 2.8 - Điều kiện dừng GA">
    <mxGraphModel dx="1100" dy="520" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1060" pageHeight="420" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="check" value="Kiểm tra&#xa;điều kiện dừng" style="rhombus;whiteSpace=wrap;html=1;fillColor=#fce4ec;strokeColor=#d88fa3;fontSize=12;fontStyle=1;fontColor=#6a2c40;" vertex="1" parent="1">
          <mxGeometry x="450" y="20" width="150" height="90" as="geometry" />
        </mxCell>

        <!-- 5 stop reasons + continue -->
        <mxCell id="b1" value="CANCELLED" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="20" y="210" width="135" height="42" as="geometry" />
        </mxCell>
        <mxCell id="b2" value="TIME_LIMIT" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="180" y="210" width="135" height="42" as="geometry" />
        </mxCell>
        <mxCell id="b3" value="MAX_EVALUATIONS" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="340" y="210" width="155" height="42" as="geometry" />
        </mxCell>
        <mxCell id="b4" value="MAX_ITERATIONS" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="520" y="210" width="145" height="42" as="geometry" />
        </mxCell>
        <mxCell id="b5" value="STAGNATION" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff5f7;strokeColor=#d88fa3;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="690" y="210" width="135" height="42" as="geometry" />
        </mxCell>
        <mxCell id="cont" value="Tiếp tục&#xa;thế hệ tiếp" style="rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#fce4ec;strokeColor=#d88fa3;fontSize=11;fontStyle=1;fontColor=#6a2c40;" vertex="1" parent="1">
          <mxGeometry x="860" y="205" width="150" height="52" as="geometry" />
        </mxCell>

        <mxCell id="end" value="Dừng, trả&#xa;RunResult" style="rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#f8bbd0;strokeColor=#c2185b;fontSize=12;fontStyle=1;fontColor=#6a2c40;" vertex="1" parent="1">
          <mxGeometry x="355" y="320" width="150" height="52" as="geometry" />
        </mxCell>

        <!-- Edges from check -->
        <mxCell id="e1" value="stop_requested()" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="check" target="b1">
          <mxGeometry x="0.2" relative="1" as="geometry"><Array as="points"><mxPoint x="88" y="65" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="e2" value="elapsed ≥ time_limit" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="check" target="b2">
          <mxGeometry x="0.35" relative="1" as="geometry"><Array as="points"><mxPoint x="248" y="95" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="e3" value="evals ≥ max_evaluations" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="check" target="b3">
          <mxGeometry x="0.45" relative="1" as="geometry"><Array as="points"><mxPoint x="490" y="140" /><mxPoint x="418" y="140" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="e4" value="iter ≥ min(gen, max_iter)" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="check" target="b4">
          <mxGeometry x="0.45" relative="1" as="geometry"><Array as="points"><mxPoint x="560" y="140" /><mxPoint x="593" y="140" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="e5" value="stagnation ≥ patience" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="check" target="b5">
          <mxGeometry x="0.35" relative="1" as="geometry"><Array as="points"><mxPoint x="758" y="95" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="e6" value="Không vi phạm" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="check" target="cont">
          <mxGeometry x="0.2" relative="1" as="geometry"><Array as="points"><mxPoint x="935" y="65" /></Array></mxGeometry>
        </mxCell>

        <!-- Edges to end -->
        <mxCell id="f1" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;" edge="1" parent="1" source="b1" target="end">
          <mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="88" y="290" /><mxPoint x="430" y="290" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="f2" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;" edge="1" parent="1" source="b2" target="end">
          <mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="248" y="290" /><mxPoint x="430" y="290" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="f3" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;" edge="1" parent="1" source="b3" target="end">
          <mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="418" y="290" /><mxPoint x="430" y="290" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="f4" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;" edge="1" parent="1" source="b4" target="end">
          <mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="593" y="290" /><mxPoint x="430" y="290" /></Array></mxGeometry>
        </mxCell>
        <mxCell id="f5" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#333333;" edge="1" parent="1" source="b5" target="end">
          <mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="758" y="290" /><mxPoint x="430" y="290" /></Array></mxGeometry>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

### 3. [Sơ đồ] Hình 2.9 quá mờ không đọc được chữ & dính hyperlink xanh ở caption

- **Vị trí:** Chương 2, Mục `2.2.9. Tổ chức mã nguồn`, **Trang 25** (`Hình 2.9. Sơ đồ kiến trúc mô-đun và luồng tương tác dữ liệu`).
- **Vấn đề:**
  1. Ảnh bị vỡ nét nghiêm trọng, toàn bộ tên file/module trong các ô hoàn toàn không đọc được.
  2. Caption `Sơ đồ kiến trúc mô-đun và luồng tương tác dữ liệu` bị định dạng link màu xanh gạch chân.
  3. `Hình 2.9` bị **bỏ sót hoàn toàn** khỏi `DANH SÁCH HÌNH ẢNH` (Trang 3).
- **Cách sửa:**
  1. Gỡ hyperlink ở caption (giữ kiểu chữ nghiêng màu đen giống các hình khác).
  2. Nhập code Draw.io XML dưới đây (đúng 5 khối chức năng và tên file thật trong `src/ga_eho_tsp/`), xuất PNG 300 DPI thay cho Hình 2.9:

```xml
<mxfile host="app.diagrams.net">
  <diagram id="arch-fixed" name="Hình 2.9 - Kiến trúc mô-đun">
    <mxGraphModel dx="1200" dy="760" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1120" pageHeight="660" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- 1. Tầng Giao diện -->
        <mxCell id="g_ui" value="1. Tầng Giao diện (gui/, cli.py)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#1976d2;verticalAlign=top;fontStyle=1;fontSize=13;fontColor=#0d47a1;" vertex="1" parent="1">
          <mxGeometry x="30" y="20" width="1060" height="110" as="geometry" />
        </mxCell>
        <mxCell id="u1" value="gui/app.py&#xa;(Cửa sổ chính)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1976d2;fontSize=11;" vertex="1" parent="1"><mxGeometry x="55" y="58" width="150" height="52" as="geometry" /></mxCell>
        <mxCell id="u2" value="gui/controls.py&#xa;(Form GA &amp; EHO)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1976d2;fontSize=11;" vertex="1" parent="1"><mxGeometry x="225" y="58" width="150" height="52" as="geometry" /></mxCell>
        <mxCell id="u3" value="gui/controller.py&#xa;(Worker Thread/Queue)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1976d2;fontSize=11;" vertex="1" parent="1"><mxGeometry x="395" y="58" width="165" height="52" as="geometry" /></mxCell>
        <mxCell id="u4" value="gui/plots.py &amp; theme.py&#xa;(Vẽ tour, hội tụ)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1976d2;fontSize=11;" vertex="1" parent="1"><mxGeometry x="580" y="58" width="165" height="52" as="geometry" /></mxCell>
        <mxCell id="u5" value="gui/export.py&#xa;(Xuất JSON/CSV/PNG)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1976d2;fontSize=11;" vertex="1" parent="1"><mxGeometry x="765" y="58" width="150" height="52" as="geometry" /></mxCell>
        <mxCell id="u6" value="cli.py&#xa;(validate/solve/benchmark)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1976d2;fontSize=11;" vertex="1" parent="1"><mxGeometry x="935" y="58" width="135" height="52" as="geometry" /></mxCell>

        <!-- 2. Dữ liệu & Thực nghiệm -->
        <mxCell id="g_data" value="2. Dữ liệu &amp; Thực nghiệm&#xa;(data/, experiments/)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff8e1;strokeColor=#f57c00;verticalAlign=top;fontStyle=1;fontSize=12;fontColor=#e65100;" vertex="1" parent="1">
          <mxGeometry x="30" y="175" width="230" height="270" as="geometry" />
        </mxCell>
        <mxCell id="d1" value="data/matrix_loader.py&#xa;(Nạp &amp; kiểm tra ma trận)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#f57c00;fontSize=11;" vertex="1" parent="1"><mxGeometry x="50" y="230" width="190" height="52" as="geometry" /></mxCell>
        <mxCell id="d2" value="data/registry.py&#xa;(Danh mục dataset)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#f57c00;fontSize=11;" vertex="1" parent="1"><mxGeometry x="50" y="300" width="190" height="48" as="geometry" /></mxCell>
        <mxCell id="d3" value="experiments/&#xa;benchmark.py, export.py" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#f57c00;fontSize=11;" vertex="1" parent="1"><mxGeometry x="50" y="366" width="190" height="54" as="geometry" /></mxCell>

        <!-- 3. Thuật toán GA -->
        <mxCell id="g_ga" value="3. Genetic Algorithm (algorithms/ga/)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fce4ec;strokeColor=#c2185b;verticalAlign=top;fontStyle=1;fontSize=12;fontColor=#880e4f;" vertex="1" parent="1">
          <mxGeometry x="290" y="175" width="380" height="270" as="geometry" />
        </mxCell>
        <mxCell id="ga0" value="solver.py (Vòng lặp tiến hóa GA)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f8bbd0;strokeColor=#c2185b;fontSize=11;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="360" y="210" width="240" height="38" as="geometry" /></mxCell>
        <mxCell id="ga1" value="initialization.py&#xa;(Random/NN/Mixed)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#c2185b;fontSize=11;" vertex="1" parent="1"><mxGeometry x="308" y="268" width="165" height="46" as="geometry" /></mxCell>
        <mxCell id="ga2" value="selection.py&#xa;(Tournament/Rank/Roulette)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#c2185b;fontSize=11;" vertex="1" parent="1"><mxGeometry x="488" y="268" width="165" height="46" as="geometry" /></mxCell>
        <mxCell id="ga3" value="crossover.py &amp; mutation.py&#xa;(OX/PMX; Inv/Swap/Ins/Scr)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#c2185b;fontSize=11;" vertex="1" parent="1"><mxGeometry x="308" y="328" width="165" height="46" as="geometry" /></mxCell>
        <mxCell id="ga4" value="survivor.py &amp; monitoring.py&#xa;(Elitism, Diversity, Adaptive)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#c2185b;fontSize=11;" vertex="1" parent="1"><mxGeometry x="488" y="328" width="165" height="46" as="geometry" /></mxCell>
        <mxCell id="ga5" value="local_search.py (Bounded 2-opt)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#c2185b;fontSize=11;" vertex="1" parent="1"><mxGeometry x="370" y="388" width="220" height="38" as="geometry" /></mxCell>

        <!-- 4. Thuật toán EHO -->
        <mxCell id="g_eho" value="4. Elephant Herding Optimization (algorithms/eho/)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e8f5e9;strokeColor=#2e7d32;verticalAlign=top;fontStyle=1;fontSize=12;fontColor=#1b5e20;" vertex="1" parent="1">
          <mxGeometry x="700" y="175" width="390" height="270" as="geometry" />
        </mxCell>
        <mxCell id="e0" value="solver.py (_solve_random_key &amp; _solve_discrete)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#c8e6c9;strokeColor=#2e7d32;fontSize=11;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="735" y="210" width="320" height="38" as="geometry" /></mxCell>
        <mxCell id="e1" value="continuous_ops.py&#xa;(Random-Key: decode, Eq. 3.1–3.4)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#2e7d32;fontSize=11;" vertex="1" parent="1"><mxGeometry x="735" y="268" width="320" height="50" as="geometry" /></mxCell>
        <mxCell id="e2" value="clans.py&#xa;(Hamming medoid)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#2e7d32;fontSize=11;" vertex="1" parent="1"><mxGeometry x="720" y="340" width="110" height="54" as="geometry" /></mxCell>
        <mxCell id="e3" value="discrete_ops.py&#xa;(Guided-swap)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#2e7d32;fontSize=11;" vertex="1" parent="1"><mxGeometry x="840" y="340" width="110" height="54" as="geometry" /></mxCell>
        <mxCell id="e4" value="separation.py&#xa;(Tách đàn rời rạc)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#2e7d32;fontSize=11;" vertex="1" parent="1"><mxGeometry x="960" y="340" width="115" height="54" as="geometry" /></mxCell>

        <!-- 5. Miền dùng chung -->
        <mxCell id="g_dom" value="5. Miền dùng chung (domain/)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ede7f6;strokeColor=#5e35b1;verticalAlign=top;fontStyle=1;fontSize=13;fontColor=#311b92;" vertex="1" parent="1">
          <mxGeometry x="30" y="490" width="1060" height="115" as="geometry" />
        </mxCell>
        <mxCell id="m1" value="domain/models.py&#xa;(TSPProblem, GAConfig, EHOConfig,&#xa;IterationStat, RunResult)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#5e35b1;fontSize=11;" vertex="1" parent="1"><mxGeometry x="60" y="528" width="290" height="60" as="geometry" /></mxCell>
        <mxCell id="m2" value="domain/objective.py&#xa;(validate_matrix, validate_route,&#xa;route_length)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#5e35b1;fontSize=11;" vertex="1" parent="1"><mxGeometry x="380" y="528" width="230" height="60" as="geometry" /></mxCell>
        <mxCell id="m3" value="domain/operators.py&#xa;(random_permutation)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#5e35b1;fontSize=11;" vertex="1" parent="1"><mxGeometry x="640" y="528" width="185" height="60" as="geometry" /></mxCell>
        <mxCell id="m4" value="domain/protocols.py&#xa;(Solver, ProgressCallback,&#xa;StopRequested)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#5e35b1;fontSize=11;" vertex="1" parent="1"><mxGeometry x="855" y="528" width="205" height="60" as="geometry" /></mxCell>

        <!-- Arrows between layers -->
        <mxCell id="a1" value="Nạp dataset / chạy batch" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1.8;strokeColor=#444444;fontSize=10;" edge="1" parent="1" source="g_ui" target="g_data"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="a2" value="Gọi GA solver" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1.8;strokeColor=#444444;fontSize=10;" edge="1" parent="1" source="g_ui" target="g_ga"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="a3" value="Gọi EHO solver" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1.8;strokeColor=#444444;fontSize=10;" edge="1" parent="1" source="g_ui" target="g_eho"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="a4" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1.8;strokeColor=#5e35b1;" edge="1" parent="1" source="g_data" target="g_dom"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="a5" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1.8;strokeColor=#5e35b1;" edge="1" parent="1" source="g_ga" target="g_dom"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="a6" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1.8;strokeColor=#5e35b1;" edge="1" parent="1" source="g_eho" target="g_dom"><mxGeometry relative="1" as="geometry" /></mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

### 4. [Toán học] Tính sai tọa độ thứ 5 của `p_center` và chi phí Matriarch mới trong ví dụ `06Cities-1248`

- **Vị trí:** Chương 3, Mục `3.3.3. Giải thích quá trình cập nhật một thế hệ`, **Trang 36** (Ví dụ minh họa `06Cities-1248`).
- **Vấn đề:**
  - Chiều thứ 5 của 5 vector là `-0,88; -2,43; 4,37; 1,09; -4,52`. Trung bình cộng chính xác là `(-0,88 - 2,43 + 4,37 + 1,09 - 4,52) / 5 = -2,37 / 5 = -0,474` (báo cáo tính nhầm thành `-0,122`).
  - Vì `β = 0,1 > 0` không làm đổi thứ tự `argsort(p_center)`, vector `p_center = (0,600; 0,074; -0,220; 0,134; -0,474)` giải mã ra tour `(0, 5, 3, 2, 4, 1)` có chi phí chính xác trên `data/06Cities-1248.txt` là **`1502`** (không phải `1995`).
  - Do đó, trong quần thể mới ở Bước 2, cá thể có chi phí thấp nhất là **Voi 5 (`1502`)** chứ không phải Voi 1 (`1522`). Tuy nhiên `1502 > 1498` nên kết luận `pbest = 1498` vẫn được giữ nguyên.

- **Cách sửa chính xác (Trang 36):**
  1. Công thức tâm clan ở cuối Bước 1:
     - **Cũ:** `p_center = (0,600; 0,074; -0,220; 0,134; -0,122)`
     - **Sửa thành:** `p_center = (0,600; 0,074; -0,220; 0,134; -0,474)`
  2. Dòng cuối bảng Bước 2 (`Voi 5 | Matriarch`):
     - **Cũ:** `5 | Matriarch | 1995`
     - **Sửa thành:** `5 | Matriarch | 1502`
  3. Đoạn văn ngay dưới bảng Bước 2:
     - **Cũ:**
       > `Kết quả cho thấy voi 1 có chi phí thấp nhất trong quần thể mới là 1522. Tuy nhiên, nghiệm tốt nhất trước cập nhật có chi phí 1498 nên pbest vẫn được giữ nguyên.`
     - **Sửa thành:**
       > `Kết quả cho thấy voi 5 (Matriarch mới, giải mã từ β·p_center cho tour (0, 5, 3, 2, 4, 1)) có chi phí thấp nhất trong quần thể mới là 1502 (tiếp theo là voi 1 với 1522). Tuy nhiên, nghiệm tốt nhất trước cập nhật có chi phí 1498 nên pbest vẫn được giữ nguyên.`

---

### 5. [Sơ đồ + Trình bày] Lỗi chính tả `MAX_EVALUATION!` trong Hình 3.8 và caption bị tách sang trang sau

- **Vị trí:** Chương 3, Mục `3.4.3`, **Trang 38** (ảnh) và **Trang 39** (caption `Hình 3.8. Sơ đồ quy trình kiểm tra điều kiện dừng EHO.`).
- **Vấn đề:**
  1. Trong hình, ô màu đỏ ghi `MAX_EVALUATION!` — sai chính tả so với mã nguồn `solver.py` (trả về chuỗi `"MAX_EVALUATIONS"`, có chữ `S` và không có dấu `!`).
  2. Ảnh nằm cuối trang 38 nhưng caption `Hình 3.8` bị đẩy sang đầu trang 39 (cần chọn `Keep with next` cho đoạn chứa ảnh trong Word).
- **Cách sửa — Code Draw.io XML thay thế Hình 3.8:**

```xml
<mxfile host="app.diagrams.net">
  <diagram id="eho-stop-fixed" name="Hình 3.8 - Điều kiện dừng EHO">
    <mxGraphModel dx="1120" dy="420" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1060" pageHeight="340" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="s0" value="Kiểm tra&#xa;trước mỗi&#xa;candidate" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#455a64;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="20" y="75" width="95" height="60" as="geometry" />
        </mxCell>
        <mxCell id="d1" value="stop_requested?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#fff3e0;strokeColor=#bf8f50;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="150" y="55" width="120" height="100" as="geometry" />
        </mxCell>
        <mxCell id="r1" value="CANCELLED" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffebee;strokeColor=#c62828;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="330" y="20" width="110" height="36" as="geometry" />
        </mxCell>

        <mxCell id="d2" value="Hết time&#xa;limit?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#fff3e0;strokeColor=#bf8f50;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="330" y="105" width="115" height="95" as="geometry" />
        </mxCell>
        <mxCell id="r2" value="TIME_LIMIT" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffebee;strokeColor=#c62828;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="515" y="75" width="110" height="36" as="geometry" />
        </mxCell>

        <mxCell id="d3" value="Đủ max&#xa;evals?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#fff3e0;strokeColor=#bf8f50;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="515" y="150" width="115" height="95" as="geometry" />
        </mxCell>
        <mxCell id="r3" value="MAX_EVALUATIONS" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffebee;strokeColor=#c62828;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="705" y="135" width="145" height="36" as="geometry" />
        </mxCell>
        <mxCell id="act" value="Tạo &amp; đánh giá&#xa;candidate,&#xa;cập nhật pbest" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e8f5e9;strokeColor=#2e7d32;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="705" y="205" width="145" height="58" as="geometry" />
        </mxCell>
        <mxCell id="fin" value="Đủ thế hệ → Commit quần thể;&#xa;đạt min(iterations, max_iterations)&#xa;→ MAX_ITERATIONS.&#xa;Dừng giữa thế hệ → Không commit,&#xa;trả RunResult với pbest." style="rounded=0;whiteSpace=wrap;html=1;fillColor=#fff8e1;strokeColor=#bf8f50;fontSize=10.5;" vertex="1" parent="1">
          <mxGeometry x="880" y="135" width="165" height="145" as="geometry" />
        </mxCell>

        <mxCell id="e01" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;" edge="1" parent="1" source="s0" target="d1"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="e1y" value="Có" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;fontSize=10;" edge="1" parent="1" source="d1" target="r1"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="e1n" value="Không" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;fontSize=10;" edge="1" parent="1" source="d1" target="d2"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="e2y" value="Có" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;fontSize=10;" edge="1" parent="1" source="d2" target="r2"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="e2n" value="Không" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;fontSize=10;" edge="1" parent="1" source="d2" target="d3"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="e3y" value="Có" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;fontSize=10;" edge="1" parent="1" source="d3" target="r3"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="e3n" value="Không" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;fontSize=10;" edge="1" parent="1" source="d3" target="act"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="ef1" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#333333;" edge="1" parent="1" source="act" target="fin"><mxGeometry relative="1" as="geometry" /></mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

### 6. [Ảnh notebook + Nội dung] Hình 4.14 không lấy từ Notebook 6 và đọc sai mốc hội tụ

- **Vị trí:** Chương 4, Mục `4.6. So sánh GA và EHO`, **Trang 57** (`Hình 4.14` và đoạn `Nhận xét biểu đồ hội tụ`).
- **Vấn đề:**
  1. `Hình 4.14` trong báo cáo là đồ thị vẽ tay xấp xỉ chỉ gồm ~7 điểm rời rạc nối thẳng, **không phải** biểu đồ hội tụ thật xuất từ notebook.
  2. Vì đọc theo hình vẽ xấp xỉ 7 điểm đó, đoạn nhận xét bên dưới ghi sai mốc dừng cải thiện: ghi EHO dừng sau ~`3.700` lần đánh giá và D-EHO dừng ở ~`1.500` lần đánh giá. Trên đường hội tụ thật trong notebook `Experiment6-EHO-vs-GA.ipynb`, EHO dừng cải thiện ở **khoảng `3.360` lần đánh giá** và D-EHO dừng ở **khoảng `1.120` lần đánh giá**.
- **Cách sửa ảnh Hình 4.14:**
  - Lấy trực tiếp ảnh biểu đồ (`48-city convergence · seed 11 · budget 6,000`) từ output của **Notebook `Experiment/Experiment6-EHO-vs-GA.ipynb`, Cell 9** (nhấp chuột phải vào ảnh trong Jupyter/VS Code → *Save Image As...* rồi chèn thay cho Hình 4.14).
- **Cách sửa nội dung (Trang 57, ngay dưới Hình 4.14):**
  - **Đoạn cũ:**
    > `Nhận xét biểu đồ hội tụ: EHO (Random-Key) giảm chậm và dừng cải thiện sau khoảng 3.700 lần đánh giá (100.740), D-EHO dừng sớm hơn nữa (khoảng 1.500 lần, đạt 104.397), trong khi GA tiếp tục giảm ổn định đến hết ngân sách 6.000 lần đánh giá (57.933).`
  - **Sửa thành:**
    > `Nhận xét biểu đồ hội tụ: EHO (Random-Key) giảm chậm theo từng nấc và dừng cải thiện từ khoảng 3.360 lần đánh giá (đạt 100.740), D-EHO dừng sớm hơn nữa từ khoảng 1.120 lần đánh giá (đạt 104.397), trong khi GA tiếp tục giảm ổn định gần hết ngân sách 6.000 lần đánh giá (đạt 57.933).`

---

### 7. [Số liệu bảng + Nội dung] Lệch số liệu Runtime ở Experiment 4 (Bảng 4.5, 4.7, 4.8, 4.9 & Mục 4.4.4)

- **Vị trí:** Chương 4, Mục `4.4`, **Trang 49–51**.
- **Vấn đề:** Số liệu cột `Runtime trung bình (giây)` trong các bảng 4.5, 4.7, 4.8, 4.9 và con số `46,70%` ở Mục 4.4.4 đang lấy từ lần chạy cũ, **không khớp với output đang lưu trong `Experiment/Experiment_4.ipynb`** (chỉ có Bảng 4.6 là khớp `0,1283`).
- **Cách sửa chi tiết theo từng bảng (nguồn: `Experiment/Experiment_4.ipynb`):**

| Vị trí trong báo cáo | Nguồn notebook | Dòng / Ô cần sửa | Giá trị cũ | Sửa thành |
|---|---|---|---|---|
| **Bảng 4.5** (Trang 49) | `Experiment_4.ipynb` — Cell 8 | Baseline ngẫu nhiên — Runtime | `0,1158` | **`0,1041`** |
| **Bảng 4.5** (Trang 49) | `Experiment_4.ipynb` — Cell 8 | Nearest Neighbor — Runtime | `0,1110` | **`0,1036`** |
| **Bảng 4.7** (Trang 50) | `Experiment_4.ipynb` — Cell 14 | Mutation cố định 0,15 — Runtime | `0,1713` | **`0,1404`** |
| **Bảng 4.7** (Trang 50) | `Experiment_4.ipynb` — Cell 14 | Adaptive mutation — Runtime | `0,1550` | **`0,1414`** |
| **Bảng 4.8** (Trang 51) | `Experiment_4.ipynb` — Cell 17 | Không dùng 2-opt — Runtime | `0,1713` | **`0,1404`** |
| **Bảng 4.8** (Trang 51) | `Experiment_4.ipynb` — Cell 17 | Có dùng 2-opt — Runtime | `0,0913` | **`0,0798`** |
| **Bảng 4.9** (Trang 51) | `Experiment_4.ipynb` — Cell 20 | Baseline — Runtime | `0,1713` | **`0,1404`** |
| **Bảng 4.9** (Trang 51) | `Experiment_4.ipynb` — Cell 20 | + Adaptive — Runtime | `0,1550` | **`0,1414`** |
| **Bảng 4.9** (Trang 51) | `Experiment_4.ipynb` — Cell 20 | + 2-opt — Runtime | `0,0913` | **`0,0798`** |
| **Bảng 4.9** (Trang 51) | `Experiment_4.ipynb` — Cell 20 | Best (All) — Runtime | `0,0979` | **`0,0867`** |

- **Sửa câu nhận xét Mục 4.4.4 (Trang 51):**
  - **Cũ:** `Dù rút ngắn 46,70% thời gian chạy, việc bật 2-opt khiến quãng đường trung bình tăng vọt 109,22% so với bản gốc.`
  - **Sửa thành:** `Dù rút ngắn 43,21% thời gian chạy, việc bật 2-opt khiến quãng đường trung bình tăng vọt 109,22% so với bản gốc.`

---

### 8. [Số liệu bảng + Nội dung] Lệch số liệu Runtime ở Experiment 6 (Bảng 4.12 & Nhận xét, Trang 56)

- **Vị trí:** Chương 4, Mục `4.6`, **Trang 56** (`Bảng 4.12` và gạch đầu dòng đầu tiên ngay dưới bảng).
- **Vấn đề:** Cả 3 cột thời gian (`EHO time (s)`, `D-EHO time (s)`, `GA time (s)`) trong Bảng 4.12 không khớp với **Bảng 6.3 (Cell 7)** của `Experiment/Experiment6-EHO-vs-GA.ipynb`, kéo theo tỷ lệ so sánh tốc độ trong đoạn nhận xét cũng bị lệch.
- **Cách sửa 3 cột thời gian của Bảng 4.12 (nguồn: `Experiment/Experiment6-EHO-vs-GA.ipynb`, Cell 7 — Bảng 6.3):**

| Dataset | EHO time (s) *(cũ → mới)* | D-EHO time (s) *(cũ → mới)* | GA time (s) *(cũ → mới)* |
|---|---|---|---|
| `03Cities-6` | `0,024` → **`0,0216`** | `0,222` → **`0,2164`** | `0,039` → **`0,0376`** |
| `04Cities-189` | `0,033` → **`0,0242`** | `0,221` → **`0,2585`** | `0,040` → **`0,0478`** |
| `06Cities-1248` | `0,030` → **`0,0330`** | `0,279` → **`0,3091`** | `0,044` → **`0,0551`** |
| `15Cities-1194` | `0,059` → **`0,0588`** | `0,357` → **`0,4227`** | `0,055` → **`0,0618`** |
| `26Cities-937` | `0,069` → **`0,0824`** | `0,467` → **`0,5387`** | `0,070` → **`0,0740`** |
| `42Cities-699` | `0,101` → **`0,1262`** | `0,616` → **`0,7374`** | `0,091` → **`0,1120`** |
| `48Cities-33523` | `0,157` → **`0,1489`** | `0,659` → **`0,8034`** | `0,105` → **`0,1108`** |

- **Sửa câu nhận xét ngay dưới Bảng 4.12 (Trang 56):**
  - **Cũ:** `EHO (Random-Key) có thời gian chạy gần tương đương GA (khoảng 0,6 đến 1,5 lần). D-EHO chậm hơn GA khoảng 6 lần ở 48 thành phố, do chi phí tính Hamming medoid O(m²n) mỗi clan mỗi thế hệ và các bước guided-swap.`
  - **Sửa thành:** `EHO (Random-Key) có thời gian chạy gần tương đương GA (khoảng 0,5 đến 1,3 lần). D-EHO chậm hơn GA khoảng 7,3 lần ở 48 thành phố (0,8034s so với 0,1108s), do chi phí tính Hamming medoid O(m²n) mỗi clan mỗi thế hệ và các bước guided-swap.`

---

### 9. [Code mới nhất vs Phụ lục] Sai câu lệnh CLI `validate` ở Phụ lục

- **Vị trí:** `PHỤ LỤC`, mục `Kiểm tra cài đặt`, **Trang 67**.
- **Vấn đề:** Báo cáo viết lệnh `python -m ga_eho_tsp.cli validate` và nói lệnh này kiểm tra tất cả file trong `data/`. Thực tế trong `src/ga_eho_tsp/cli.py` (dòng 24–25), lệnh `validate` **bắt buộc** tham số `--dataset` (`validate.add_argument("--dataset", required=True)`) và chỉ kiểm tra 1 file mỗi lần gọi. Chạy lệnh cũ sẽ báo lỗi thiếu tham số.
- **Cách sửa (Trang 67):**
  - **Đoạn cũ:**
    ```text
    Kiểm tra tất cả bộ dữ liệu:
    python -m ga_eho_tsp.cli validate
    Lệnh này sẽ kiểm tra tất cả file trong thư mục data/, in ra thông báo hợp lệ cho từng ma trận (tên bài, số thành phố, tính đối xứng, đường chéo 0, giá trị hữu hạn).
    ```
  - **Sửa thành:**
    ```text
    Kiểm tra một bộ dữ liệu (ví dụ 15 thành phố):
    python -m ga_eho_tsp.cli validate --dataset data/15Cities-1194.txt

    Hoặc kiểm tra toàn bộ các file trong thư mục data/ trên PowerShell:
    Get-ChildItem data\*.txt | ForEach-Object { python -m ga_eho_tsp.cli validate --dataset $_.FullName }

    Lệnh sẽ in ra thông báo hợp lệ cho từng ma trận (tên bài, số thành phố, tính đối xứng, đường chéo 0, giá trị hữu hạn).
    ```

---

### 10. [Mục lục] `DANH SÁCH HÌNH ẢNH` sai toàn bộ số trang (+1 trang) và thiếu `Hình 2.9`

- **Vị trí:** `DANH SÁCH HÌNH ẢNH`, **Trang 3**.
- **Vấn đề:** Toàn bộ 28 mục đang lệch `+1` trang so với số trang thực tế trong PDF, và `Hình 2.9` (Trang 25) bị thiếu hoàn toàn.
- **Cách sửa:** Trong Word, gán đúng Caption style cho `Hình 2.9` (Trang 25), sau đó nhấp chuột phải vào `DANH SÁCH HÌNH ẢNH` → **Update Field** → **Update entire table** (làm tương tự cho `MỤC LỤC` và `DANH MỤC BẢNG BIỂU` sau khi hoàn tất mọi chỉnh sửa).
  - *Đối chiếu nhanh số trang thực tế hiện tại:* Hình 1.1 (**6**), Hình 2.1 (**10**), Hình 2.2 (**12**), Hình 2.3 (**14**), Hình 2.4 (**15**), Hình 2.5 (**17**), Hình 2.6 (**19**), Hình 2.7 (**20**), Hình 2.8 (**22**), **Hình 2.9 (25 — bổ sung)**, Hình 3.1 (**30**), Hình 3.2 (**31**), Hình 3.3 (**32**), Hình 3.4 (**33**), Hình 3.5–3.6 (**34**), Hình 3.7 (**37**), Hình 3.8 (**38**), Hình 4.1–4.2 (**45**), Hình 4.3 (**46**), Hình 4.4–4.5 (**49**), Hình 4.6–4.9 (**52**), Hình 4.10–4.13 (**54**), Hình 4.14 (**57**), Hình 5.1 (**59**), Hình 5.2–5.3 (**60**), Hình 5.4–5.5 (**61**).

---

## PHẦN 2. CÁC ĐIỂM NÊN SỬA (TÍNH NHẤT QUÁN, BIỂU ĐỒ, TÀI LIỆU THAM KHẢO & HÌNH THỨC)

---

### 11. [Nhất quán nội dung] Mục 3.2.6 dẫn chiếu sai `(xem mục 4.6)` cho `preserve_global_best`

- **Vị trí:** Chương 3, Mục `3.2.6`, **Trang 34** (đoạn cuối trước Hình 3.5).
- **Vấn đề:** Đoạn văn viết `preserve_global_best` được bổ sung để khảo sát thực nghiệm ở mục 4.6, nhưng mục 4.6 **không có** thí nghiệm bật/tắt `preserve_global_best` cho EHO Random-Key (chỉ bật cho D-EHO), và Mục `5.2.2` (Trang 62) lại liệt kê việc bật `preserve_global_best` cho EHO là *hướng phát triển*.
- **Cách sửa:**
  - **Cũ:** `Đây là cơ chế mở rộng được bổ sung nhằm khảo sát thực nghiệm và đánh giá ảnh hưởng của việc bảo tồn nghiệm tốt nhất đến hiệu quả tìm kiếm của thuật toán (xem mục 4.6).`
  - **Sửa thành:** `Đây là cơ chế mở rộng được giữ ở trạng thái tắt (False) cho EHO Random-Key nguyên bản trong các thí nghiệm chính (được bật ở biến thể đối chứng D-EHO tại mục 4.6; việc khảo sát riêng cho Random-Key thuộc hướng phát triển tại mục 5.2.2).`

---

### 12. [Code vs Bảng] Bổ sung tham số `preserve_global_best=True` (D-EHO) và `mutation_rate=0,01` (Exp 1-2)

- **Vị trí 1:** Chương 3, `Bảng 3.5`, **Trang 41** (hàng `Lưu nghiệm tốt` và `Tham số mặc định thí nghiệm` cột `D-EHO`).
  - Trong `src/ga_eho_tsp/algorithms/eho/solver.py` (dòng 414 & 428), `_solve_discrete` chỉ khôi phục archive theo clan & global best khi `preserve_global_best=True` (mặc định của `EHOConfig` là `False`).
  - **Sửa cột `D-EHO`:**
    - Hàng `Lưu nghiệm tốt`: thêm `(khi bật preserve_global_best=True)`.
    - Hàng `Tham số mặc định thí nghiệm`: đổi `α = 0,7; β = 0,3` thành `α = 0,7; β = 0,3; preserve_global_best = True`.
- **Vị trí 2:** Chương 4, `Bảng 4.2`, **Trang 42–43**:
  - Hàng `Experiment 1-2`: bổ sung `tỷ lệ đột biến 0,01` (để rõ sự khác biệt với `0,15` của Experiment 3–4).
  - Hàng `Experiment 6`: bổ sung `preserve_global_best=True` cho `D-EHO` (để minh bạch so sánh với `EHO Random-Key` dùng `preserve_global_best=False`).

---

### 13. [Biểu đồ] Hình 4.8 có 2 đường cùng màu xám không phân biệt được

- **Vị trí:** Chương 4, Mục `4.4.5`, **Trang 52** (`Hình 4.8. So sánh bật 2-opt (48 thành phố)`).
- **Vấn đề:** Cả hai đường `No 2-opt` và `With 2-opt` đều có cùng màu xám (nguyên nhân: trong `Experiment/Experiment_4.ipynb` Cell 4, dict `colors` chỉ có key `'Baseline'` và `'2-opt'`, không có `'No 2-opt'` và `'With 2-opt'` nên cả 2 rơi về `'gray'`).
- **Cách sửa:** Nếu nhóm muốn ảnh rõ ràng hơn, cập nhật dict `colors` ở Cell 4 của `Experiment_4.ipynb` thêm `'No 2-opt': '#1f77b4', 'With 2-opt': '#9467bd'` (hoặc sửa nhãn ở Cell 17 thành `'Baseline'` và `'2-opt'`), chạy lại riêng Cell 17 và thay ảnh mới vào Hình 4.8.

---

### 14. [Minh họa] Hình 1.1 là đồ thị có hướng bất đối xứng, mâu thuẫn với đoạn văn `Symmetric TSP`

- **Vị trí:** Chương 1, Mục `1.1`, **Trang 6** (`Hình 1.1. Ví dụ bài toán TSP với 5 thành phố`).
- **Vấn đề:** Đoạn văn ngay phía trên khẳng định đề tài giải **Symmetric TSP** (khoảng cách `i → j` bằng `j → i`), nhưng Hình 1.1 vẽ đồ thị có hướng với 2 cạnh ngược chiều giữa cùng một cặp đỉnh có trọng số khác nhau (`2` và `1`).
- **Cách sửa — Code Draw.io XML thay thế Hình 1.1 (Symmetric TSP 5 thành phố):**

```xml
<mxfile host="app.diagrams.net">
  <diagram id="sym-tsp-5" name="Hình 1.1 - Symmetric TSP 5 thành phố">
    <mxGraphModel dx="800" dy="460" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="640" pageHeight="400" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="c0" value="0&#xa;(Xuất phát)" style="ellipse;whiteSpace=wrap;html=1;fillColor=#e53935;strokeColor=#b71c1c;fontColor=#ffffff;fontStyle=1;fontSize=12;" vertex="1" parent="1"><mxGeometry x="480" y="150" width="82" height="82" as="geometry" /></mxCell>
        <mxCell id="c1" value="1" style="ellipse;whiteSpace=wrap;html=1;fillColor=#1e88e5;strokeColor=#0d47a1;fontColor=#ffffff;fontStyle=1;fontSize=14;" vertex="1" parent="1"><mxGeometry x="270" y="30" width="54" height="54" as="geometry" /></mxCell>
        <mxCell id="c2" value="2" style="ellipse;whiteSpace=wrap;html=1;fillColor=#1e88e5;strokeColor=#0d47a1;fontColor=#ffffff;fontStyle=1;fontSize=14;" vertex="1" parent="1"><mxGeometry x="80" y="155" width="54" height="54" as="geometry" /></mxCell>
        <mxCell id="c3" value="3" style="ellipse;whiteSpace=wrap;html=1;fillColor=#1e88e5;strokeColor=#0d47a1;fontColor=#ffffff;fontStyle=1;fontSize=14;" vertex="1" parent="1"><mxGeometry x="170" y="310" width="54" height="54" as="geometry" /></mxCell>
        <mxCell id="c4" value="4" style="ellipse;whiteSpace=wrap;html=1;fillColor=#1e88e5;strokeColor=#0d47a1;fontColor=#ffffff;fontStyle=1;fontSize=14;" vertex="1" parent="1"><mxGeometry x="410" y="310" width="54" height="54" as="geometry" /></mxCell>

        <!-- Chu trình chọn (nét đậm xanh đậm) -->
        <mxCell id="t01" value="4" style="endArrow=none;html=1;strokeWidth=3;strokeColor=#2e7d32;fontSize=13;fontStyle=1;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c0" target="c1"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="t12" value="3" style="endArrow=none;html=1;strokeWidth=3;strokeColor=#2e7d32;fontSize=13;fontStyle=1;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c1" target="c2"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="t23" value="5" style="endArrow=none;html=1;strokeWidth=3;strokeColor=#2e7d32;fontSize=13;fontStyle=1;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c2" target="c3"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="t34" value="3" style="endArrow=none;html=1;strokeWidth=3;strokeColor=#2e7d32;fontSize=13;fontStyle=1;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c3" target="c4"><mxGeometry relative="1" as="geometry" /></mxCell>
        <mxCell id="t40" value="5" style="endArrow=none;html=1;strokeWidth=3;strokeColor=#2e7d32;fontSize=13;fontStyle=1;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c4" target="c0"><mxGeometry relative="1" as="geometry" /></mxCell>

        <!-- Các cạnh khác của đồ thị đầy đủ (nét đứt mờ) -->
        <mxCell id="o02" value="7" style="endArrow=none;dashed=1;html=1;strokeWidth=1.2;strokeColor=#9e9e9e;fontSize=11;fontColor=#616161;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c0" target="c2"><mxGeometry x="-0.2" relative="1" as="geometry" /></mxCell>
        <mxCell id="o03" value="6" style="endArrow=none;dashed=1;html=1;strokeWidth=1.2;strokeColor=#9e9e9e;fontSize=11;fontColor=#616161;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c0" target="c3"><mxGeometry x="0.2" relative="1" as="geometry" /></mxCell>
        <mxCell id="o13" value="6" style="endArrow=none;dashed=1;html=1;strokeWidth=1.2;strokeColor=#9e9e9e;fontSize=11;fontColor=#616161;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c1" target="c3"><mxGeometry x="-0.2" relative="1" as="geometry" /></mxCell>
        <mxCell id="o14" value="7" style="endArrow=none;dashed=1;html=1;strokeWidth=1.2;strokeColor=#9e9e9e;fontSize=11;fontColor=#616161;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c1" target="c4"><mxGeometry x="0.2" relative="1" as="geometry" /></mxCell>
        <mxCell id="o24" value="8" style="endArrow=none;dashed=1;html=1;strokeWidth=1.2;strokeColor=#9e9e9e;fontSize=11;fontColor=#616161;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="c2" target="c4"><mxGeometry x="0.15" relative="1" as="geometry" /></mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

### 15. [Tài liệu tham khảo] Thiếu trích dẫn `Bean (1994)`

- **Vị trí:** `TÀI LIỆU THAM KHẢO`, **Trang 64** (sau `Applegate et al., 2006`).
- **Vấn đề:** Mục `3.2.1` (Trang 28) trích dẫn `(Bean, 1994)` cho phương pháp mã hóa Random-Key, nhưng mục Tài liệu tham khảo không liệt kê tài liệu này.
- **Cách sửa:** Bổ sung mục sau theo đúng thứ tự bảng chữ cái (ngay sau `Applegate et al., 2006`):
  > `Bean, J. C. (1994). Genetic algorithms and random keys for sequencing and optimization. ORSA Journal on Computing, 6(2), 154–160. https://doi.org/10.1287/ijoc.6.2.154`

---

### 16. [Phụ lục] Mục `Chạy giao diện GUI` chỉ liệt kê GA, thiếu EHO

- **Vị trí:** `PHỤ LỤC`, **Trang 67–68** (danh sách tính năng dưới `python Demo.py`).
- **Vấn đề:** Chỉ ghi `Điều chỉnh các tham số GA...` và `Chạy GA...`, trong khi GUI mới nhất (`ga_eho_tsp.gui`, minh họa ở Hình 5.1–5.5) đã hỗ trợ cả **GA** và **EHO** (cả hai biến thể `random_key` và `discrete`).
- **Cách sửa:**
  - **Cũ:**
    > `- Điều chỉnh các tham số GA (population, generations, mutation rate, v.v.)`
    > `- Chọn selection/crossover/mutation method`
    > `- Chạy GA và xem tiến trình real-time`
  - **Sửa thành:**
    > `- Chọn thuật toán GA hoặc EHO (Random-Key / Discrete) và điều chỉnh các tham số tương ứng (population, generations, mutation rate, số clan, α, β, v.v.)`
    > `- Chọn toán tử selection/crossover/mutation (đối với GA) hoặc cấu hình clan/tách đàn (đối với EHO)`
    > `- Chạy thuật toán và theo dõi tiến trình real-time, xuất kết quả JSON/CSV/PNG`

---

### 17. [Khả năng tái lập] Lưu ý về `Bảng 4.13` (thí nghiệm `n = 26, 48, 100, 200`)

- **Vị trí:** Chương 4, Mục `4.6`, **Trang 56–57** (`Bảng 4.13`).
- **Vấn đề:** Trong 5 notebook thuộc thư mục `Experiment/`, **không có** cell nào chạy thí nghiệm mở rộng `n = 100` và `n = 200` (tự sinh, `seed=1`) với 3 seed `[11, 23, 37]`.
- **Khuyến nghị:** Nếu giảng viên kiểm tra đối chiếu báo cáo với notebook trên GitHub, nhóm nên bổ sung 1 cell phụ lục vào cuối `Experiment6-EHO-vs-GA.ipynb` (hoặc 1 script riêng) sinh ra đúng Bảng 4.13, hoặc ghi chú rõ trong báo cáo đây là thí nghiệm mở rộng chạy riêng ngoài 7 dataset chuẩn.

---

### 18. [Hình thức trình bày — Polish nhỏ]

1. **Trang bìa (Trang 1):**
   - Sửa lỗi dư khoảng trắng trước dấu phẩy: `TP. Hồ Chí Minh , ngày 20 tháng 12 năm 2026` → `TP. Hồ Chí Minh, ngày 20 tháng 12 năm 2026`.
   - Ẩn số trang `1` ở góc phải dưới (đang đè lên họa tiết viền) bằng cách bật `Different First Page` trong Header/Footer của Word.
2. **Bảng 4.3 (Trang 44):** Đang dùng dấu chấm thập phân (`.`) như `1354.0`, `1642.8`, trong khi Bảng 4.4–4.13 dùng dấu phẩy (`,`). Nên đổi toàn bộ sang dấu phẩy (`,`) để đồng nhất chuẩn tiếng Việt.
3. **Bảng 4.4 (Trang 46):**
   - Nới rộng cột để không bị ngắt chữ giữa từ ở tiêu đề (`Best observe / d` → `Best observed`, `Evaluati / ons/run` → `Evaluations/run`).
   - Ô `Median` hàng `3 thành phố` ghi `6,00` trong khi các hàng khác ghi 1 chữ số thập phân (`189,0`, `1248,0`...) → sửa thành `6,0`.
4. **Bảng 4.10 (Trang 52–53):** Hàng tiêu đề nằm lẻ loi ở cuối Trang 52 còn toàn bộ dữ liệu sang Trang 53 → đẩy cả bảng sang đầu Trang 53 (hoặc bật `Repeat Header Rows` + `Keep with next`).
5. **Hình 2.2 (Trang 12) & Hình 2.3 (Trang 14):**
   - Hình 2.2: Hộp `experiments.benchmark` hơi hẹp khiến chữ chạm viền → nới rộng hộp thêm ~20px.
   - Hình 2.3: Khối `Tính count = floor P × fraction` là bước xử lý (nên dùng hình chữ nhật thay vì hình thoi điều kiện).
