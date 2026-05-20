class DocumentClassifier:
    def __init__(self):
        self.categories = {
            'hr': ['salary', 'recruitment', 'employee', 'benefits', 'payroll'],
            'legal': ['litigation', 'statute', 'compliance', 'liability', 'contract'],
            'management': ['strategy', 'roadmap', 'stakeholder', 'quarterly', 'leadership']
        }

    def classify(self, text):
        text = text.lower()
        scores = {category: 0 for category in self.categories}
        
        words = text.split()
        for word in words:
            for category, keywords in self.categories.items():
                if word in keywords:
                    scores[category] += 1
        
        best_category = 'unknown'
        max_score = 0
        
        for category, score in scores.items():
            if score > max_score:
                max_score = score
                best_category = category
        
        return best_category

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python classifier.py \"your text here\"")
        sys.exit(1)
        
    classifier = DocumentClassifier()
    result = classifier.classify(sys.argv[1])
    print(f"Classification: {result}")
