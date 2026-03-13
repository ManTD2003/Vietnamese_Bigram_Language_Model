import math
import re
import random
from collections import Counter, defaultdict
from datasets import load_dataset

class OptimalVietnameseBigram:
    def __init__(self):
        self.unigram_counts = Counter()
        self.bigram_counts = Counter()
        
        # Dùng dictionary để tối ưu hóa tốc độ sinh từ (Text Generation)
        # Lưu trữ danh sách các từ nối tiếp và trọng số của chúng
        self.transitions = defaultdict(lambda: {"words": [], "weights": []})
        
        self.vocab = set()
        self.vocab_size = 0

    def preprocess_text(self, text):
        """
        Tiền xử lý văn bản: Tách câu, xóa dấu câu, lọc từ tiếng Việt hợp lệ và bọc thẻ.
        """
        text = text.lower().strip()
        text = re.sub(r'\[.*?\]', '', text)
        
        raw_sentences = re.split(r'[.!?\n]+', text)
        
        # Định nghĩa Regex chỉ chấp nhận chữ Latin (a-z) và các chữ cái có dấu tiếng Việt
        vn_chars = "a-záàảãạăắằẳẵặâấầẩẫậéèẻẽẹêếềểễệóòỏõọôốồổỗộơớờởỡợíìỉĩịúùủũụưứừửữựýỳỷỹỵđ"
        vietnamese_pattern = re.compile(f'^[{vn_chars}]+$')
        
        tokenized_sentences = []
        for sent in raw_sentences:
            clean_sent = re.sub(r'[^\w\s]', ' ', sent)
            words = clean_sent.split()
            
            valid_tokens = []
            for w in words:
                # Kiểm tra chặt chẽ: Độ dài <= 7 VÀ chỉ chứa các ký tự trong tập vn_chars
                if vietnamese_pattern.match(w):
                    valid_tokens.append(w)
            
            if len(valid_tokens) >= 2:
                tokenized_sentences.append(['<s>'] + valid_tokens + ['</s>'])
                
        return tokenized_sentences

    def train(self, corpus_text):
        """Huấn luyện mô hình từ một văn bản lớn."""
        print("Đang tiền xử lý dữ liệu và huấn luyện mô hình...")
        sentences = self.preprocess_text(corpus_text)
        
        for tokens in sentences:
            for i in range(len(tokens)):
                # Đếm unigram
                self.unigram_counts[tokens[i]] += 1
                self.vocab.add(tokens[i])
                
                # Đếm bigram và xây dựng từ điển transitions để sinh từ
                if i < len(tokens) - 1:
                    w1, w2 = tokens[i], tokens[i+1]
                    self.bigram_counts[(w1, w2)] += 1
        
        self.vocab_size = len(self.vocab)
        
        # Tiền tính toán bảng transitions cho hàm generate_sentence để chạy siêu tốc
        for (w1, w2), count in self.bigram_counts.items():
            self.transitions[w1]["words"].append(w2)
            self.transitions[w1]["weights"].append(count)
            
        print(f"Số câu: {len(sentences):,}.")
        print(f"Kích thước từ vựng (V): {self.vocab_size:,}.")

    def get_probability(self, w1, w2):
        """Tính xác suất P(w2|w1) sử dụng Laplace Smoothing (Add-1)."""
        bigram_count = self.bigram_counts.get((w1, w2), 0)
        unigram_count = self.unigram_counts.get(w1, 0)
        return (bigram_count + 1) / (unigram_count + self.vocab_size)

    def calculate_sentence_probability(self, sentence):
        """Đánh giá xác suất của một câu, trả về cả xác suất thô và Logarit."""
        # Preprocess xem câu này như 1 đoạn text nhỏ
        tokens_list = self.preprocess_text(sentence)
        if not tokens_list:
            print("Câu không hợp lệ hoặc quá ngắn.")
            return 0.0, float('-inf')
            
        tokens = tokens_list[0] # Lấy câu đầu tiên sau khi xử lý
        
        prob = 1.0
        log_prob = 0.0
        
        print(f"\n--- ĐÁNH GIÁ XÁC SUẤT: '{sentence}' ---")
        for i in range(len(tokens) - 1):
            w1, w2 = tokens[i], tokens[i+1]
            p = self.get_probability(w1, w2)
            
            prob *= p
            log_prob += math.log2(p)
            
            print(f"  P({w2:10s} | {w1:10s}) = {p:.6e}")
            
        print(f"\nXác suất thô P(Câu) = {prob:.10e}")
        print(f"\nXác suất Log2(Câu)  = {log_prob:.4f}")
        
        return prob, log_prob

    def generate_sentence(self, max_length=20):
        """Sinh câu tự nhiên dựa trên các bigram thực tế đã xuất hiện."""
        current_word = '<s>'
        sentence = []
        
        for _ in range(max_length):
            # Lấy danh sách các từ nối tiếp hợp lệ từ bảng transitions đã chuẩn bị
            next_words_data = self.transitions.get(current_word)
            
            # Nếu gặp từ cụt (không có từ nào nối tiếp trong dữ liệu huấn luyện)
            if not next_words_data or not next_words_data["words"]:
                break
                
            candidates = next_words_data["words"]
            weights = next_words_data["weights"]
            
            # Chọn ngẫu nhiên dựa trên trọng số thực tế (tần suất)
            next_word = random.choices(candidates, weights=weights, k=1)[0]
            
            if next_word == '</s>':
                break
                
            sentence.append(next_word)
            current_word = next_word
            
        return " ".join(sentence)

def train_model_with_wikipedia(num_articles=1000):
    print(f"Bắt đầu tải {num_articles} bài viết từ Wikipedia tiếng Việt...")
    
    # 1. Tải dataset theo yêu cầu của bạn
    dataset = load_dataset(
        # "wikimedia/wikipedia", "20231101.vi",
        "vietgpt/wikipedia_vi",
        split=f"train[:{num_articles}]",
    )
    
    # 2. Gộp nội dung tất cả các bài viết thành một biến text khổng lồ (corpus)
    print("Đang trích xuất và gộp nội dung văn bản...")
    corpus_text = "\n".join(article["text"] for article in dataset)
    print(f"Tổng dung lượng văn bản: {len(corpus_text):,} ký tự.")
    
    # 3. Khởi tạo và huấn luyện mô hình
    model = OptimalVietnameseBigram()
    model.train(corpus_text)
    
    return model

if __name__ == "__main__":
    # Đặt số lượng bài viết bạn muốn train. 
    trained_model = train_model_with_wikipedia(num_articles=100000)
    
    print("\n" + "="*50)
    trained_model.calculate_sentence_probability("Hôm nay trời đẹp lắm")
    
    print("\n" + "="*50)
    print("--- SINH CÂU TỰ ĐỘNG TỪ WIKIPEDIA ---")
    for i in range(5):
        # max_length=15 để câu sinh ra không quá lê thê
        print(f"Câu {i+1}: {trained_model.generate_sentence(max_length=15)}")