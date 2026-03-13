### Xây dựng Mô hình Bigram Tiếng Việt Mức Âm Tiết

**Yêu cầu:**
1. Xây dựng một Mô hình ngôn ngữ [bigram] cho tiếng Việt mức âm tiết.
2. Tính xác suất của một câu "Hôm nay trời đẹp lắm"
3. Sinh ra một số câu bằng mô hình đã xây dựng

---

## 📊 Kết quả chạy

### Dữ liệu huấn luyện

```
Dataset: Wikipedia tiếng Việt (Hugging Face Datasets)
Số bài viết: 100000
Tổng dung lượng văn bản: 232,797,630 ký tự
Số câu sau xử lý: 2,075,765
Kích thước từ vựng (V): 296,405 từ
```

### Kết quả tính xác suất câu "Hôm nay trời đẹp lắm"

```
--- ĐÁNH GIÁ XÁC SUẤT: 'Hôm nay trời đẹp lắm' ---
  P(hôm        | <s>       ) = 1.424856e-04
  P(nay        | hôm       ) = 1.895079e-03
  P(trời       | nay       ) = 1.181331e-05
  P(đẹp        | trời      ) = 2.583971e-05
  P(lắm        | đẽp       ) = 1.973379e-05
  P(</s>       | lắm       ) = 9.748260e-04

Xác suất thô P(Câu) = 1.5856058396e-24
Xác suất Log2(Câu)  = -79.0612
```

### Câu sinh tự động từ mô hình

```
Câu 1: ngày sinh ra địa điểm học dị giáo dục vnch vì đây đã biết viết
Câu 2: ở việt nam chiếu theo điều kiện phát âm nhạc truyền thống về khoảng ngày
Câu 3: ở ngôi hán trung học đã tự mình muốn người dân chúng
Câu 4: đại tá
Câu 5: từ biển đảo suối với sản thì lễ chính phủ howard thật là một đô
```

---

## 📋 Hướng dẫn sử dụng

### Cài đặt

**Yêu cầu:**
```
Python 3.10+
```

**Cài đặt dependencies:**
```bash
pip install datasets
```

### Chạy mô hình

**1. Huấn luyện mô hình từ:**

```bash
python bigram.py
```

Lần đầu tiên, script sẽ:
1. Tải 100000 bài viết từ Wikipedia tiếng Việt
2. Huấn luyện mô hình bigram
3. Tính xác suất câu "Hôm nay trời đẽp lắm"
4. Sinh 5 câu tự động

**Output:**
```
Đang trích xuất và gộp nội dung văn bản...
Tổng dung lượng văn bản: 232,797,630 ký tự.
Đang tiền xử lý dữ liệu và huấn luyện mô hình...
Số câu: 2,075,765.
Kích thước từ vựng (V): 296,405.

==================================================

--- ĐÁNH GIÁ XÁC SUẤT: 'Hôm nay trời đẹp lắm' ---
  P(hôm        | <s>       ) = 1.424856e-04
  P(nay        | hôm       ) = 1.895079e-03
  P(trời       | nay       ) = 1.181331e-05
  P(đẹp        | trời      ) = 2.583971e-05
  P(lắm        | đẹp       ) = 1.973379e-05
  P(</s>       | lắm       ) = 9.748260e-04

Xác suất thô P(Câu) = 1.5856058396e-24

Xác suất Log2(Câu)  = -79.0612

==================================================
--- SINH CÂU TỰ ĐỘNG ---
Câu 1: ngày sinh ra địa điểm học dị giáo dục vnch vì đây đã biết viết
Câu 2: ở việt nam chiếu theo điều kiện phát âm nhạc truyền thống về khoảng ngày
...
```
