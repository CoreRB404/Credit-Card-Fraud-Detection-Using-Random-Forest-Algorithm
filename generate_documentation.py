# =============================================================================
# GENERATE PDF DOCUMENTATION FOR CREDIT CARD FRAUD DETECTION PROJECT
# =============================================================================

from fpdf import FPDF
from datetime import datetime

class ProjectDocumentation(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
        
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 9)
            self.cell(0, 10, 'Credit Card Fraud Detection Using Random Forest Algorithm', 0, 0, 'C')
            self.ln(10)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
    
    def chapter_title(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_fill_color(41, 128, 185)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, title, 0, 1, 'L', True)
        self.set_text_color(0, 0, 0)
        self.ln(5)
    
    def section_title(self, title):
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(41, 128, 185)
        self.cell(0, 8, title, 0, 1, 'L')
        self.set_text_color(0, 0, 0)
        self.ln(2)
    
    def subsection_title(self, title):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(52, 73, 94)
        self.cell(0, 7, title, 0, 1, 'L')
        self.set_text_color(0, 0, 0)
        self.ln(1)
    
    def body_text(self, text):
        self.set_font('Helvetica', '', 11)
        self.multi_cell(0, 6, text)
        self.ln(3)
    
    def bullet_point(self, text):
        self.set_font('Helvetica', '', 11)
        self.set_x(self.l_margin)
        self.multi_cell(0, 6, "  - " + text)
    
    def numbered_item(self, number, text):
        self.set_font('Helvetica', '', 11)
        self.set_x(self.l_margin)
        self.multi_cell(0, 6, f"  {number}. {text}")
    
    def code_block(self, code):
        self.set_font('Courier', '', 9)
        self.set_fill_color(240, 240, 240)
        self.multi_cell(0, 5, code, 0, 'L', True)
        self.set_font('Helvetica', '', 11)
        self.ln(3)
    
    def table_header(self, headers, widths):
        self.set_font('Helvetica', 'B', 10)
        self.set_fill_color(41, 128, 185)
        self.set_text_color(255, 255, 255)
        for header, width in zip(headers, widths):
            self.cell(width, 8, header, 1, 0, 'C', True)
        self.ln()
        self.set_text_color(0, 0, 0)
    
    def table_row(self, data, widths, fill=False):
        self.set_font('Helvetica', '', 10)
        if fill:
            self.set_fill_color(245, 245, 245)
        for item, width in zip(data, widths):
            self.cell(width, 7, str(item), 1, 0, 'C', fill)
        self.ln()


def generate_documentation():
    pdf = ProjectDocumentation()
    
    # =========================================================================
    # TITLE PAGE
    # =========================================================================
    pdf.add_page()
    pdf.set_font('Helvetica', 'B', 28)
    pdf.ln(40)
    pdf.cell(0, 15, 'CREDIT CARD FRAUD DETECTION', 0, 1, 'C')
    pdf.set_font('Helvetica', 'B', 24)
    pdf.cell(0, 12, 'Using Random Forest Algorithm', 0, 1, 'C')
    pdf.ln(20)
    
    pdf.set_font('Helvetica', '', 14)
    pdf.cell(0, 10, 'A Machine Learning Project Report', 0, 1, 'C')
    pdf.ln(30)
    
    pdf.set_font('Helvetica', 'B', 12)
    pdf.cell(0, 8, 'Dataset: Kaggle Credit Card Fraud Detection', 0, 1, 'C')
    pdf.cell(0, 8, '(mlg-ulb/creditcardfraud)', 0, 1, 'C')
    pdf.ln(20)
    
    pdf.set_font('Helvetica', '', 12)
    pdf.cell(0, 8, 'Author: [Your Name]', 0, 1, 'C')
    pdf.cell(0, 8, f'Date: {datetime.now().strftime("%B %Y")}', 0, 1, 'C')
    
    # =========================================================================
    # TABLE OF CONTENTS
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('TABLE OF CONTENTS')
    pdf.ln(5)
    
    toc_items = [
        ('1. Abstract', 3),
        ('2. Introduction', 4),
        ('   2.1 Background', 4),
        ('   2.2 Problem Statement', 4),
        ('   2.3 Objectives', 4),
        ('3. Literature Review', 5),
        ('4. Methodology', 6),
        ('   4.1 Dataset Description', 6),
        ('   4.2 Data Preprocessing', 7),
        ('   4.3 Handling Class Imbalance', 7),
        ('   4.4 Random Forest Algorithm', 8),
        ('5. Implementation', 9),
        ('   5.1 Tools and Libraries', 9),
        ('   5.2 Data Loading and EDA', 9),
        ('   5.3 Feature Engineering', 10),
        ('   5.4 Model Training', 10),
        ('6. Results and Evaluation', 11),
        ('   6.1 Performance Metrics', 11),
        ('   6.2 Confusion Matrix', 12),
        ('   6.3 ROC-AUC Analysis', 12),
        ('   6.4 Feature Importance', 13),
        ('7. Discussion', 14),
        ('8. Conclusion', 15),
        ('9. Future Work', 15),
        ('10. References', 16),
    ]
    
    for item, page in toc_items:
        pdf.set_font('Helvetica', '', 11)
        pdf.cell(0, 7, f'{item} {"." * (60 - len(item))} {page}', 0, 1, 'L')
    
    # =========================================================================
    # CHAPTER 1: ABSTRACT
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('1. ABSTRACT')
    
    abstract_text = """Credit card fraud has become a significant concern in the financial industry, with billions of dollars lost annually due to fraudulent transactions. This project presents a comprehensive machine learning solution for detecting fraudulent credit card transactions using the Random Forest algorithm.

The study utilizes the Kaggle Credit Card Fraud Detection dataset, which contains 284,807 transactions made by European cardholders over two days in September 2013. The dataset exhibits severe class imbalance, with only 492 (0.172%) fraudulent transactions out of the total.

To address this challenge, we implemented the Synthetic Minority Over-sampling Technique (SMOTE) to balance the training data. The Random Forest classifier was trained on the resampled data with carefully tuned hyperparameters.

The model achieved excellent performance with high precision, recall, and F1-score for fraud detection. The ROC-AUC score demonstrated strong discriminative ability between fraudulent and legitimate transactions. Feature importance analysis revealed the most significant predictors of fraud.

This project demonstrates the effectiveness of ensemble learning methods combined with proper handling of imbalanced datasets for fraud detection applications."""
    
    pdf.body_text(abstract_text)
    
    pdf.ln(5)
    pdf.set_font('Helvetica', 'B', 11)
    pdf.cell(0, 7, 'Keywords:', 0, 1, 'L')
    pdf.set_font('Helvetica', 'I', 11)
    pdf.multi_cell(0, 6, 'Credit Card Fraud, Random Forest, Machine Learning, SMOTE, Imbalanced Classification, Anomaly Detection')
    
    # =========================================================================
    # CHAPTER 2: INTRODUCTION
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('2. INTRODUCTION')
    
    pdf.section_title('2.1 Background')
    pdf.body_text("""The proliferation of digital payment systems and e-commerce has revolutionized how financial transactions are conducted globally. Credit cards have become an integral part of modern commerce, enabling convenient and secure payments across borders. However, this growth has also attracted malicious actors who exploit vulnerabilities in payment systems to commit fraud.

According to industry reports, global credit card fraud losses exceed $30 billion annually, with projections indicating continued growth. Traditional rule-based fraud detection systems are becoming increasingly inadequate against sophisticated fraud techniques. This has created an urgent need for advanced machine learning solutions capable of identifying fraudulent patterns in real-time.""")
    
    pdf.section_title('2.2 Problem Statement')
    pdf.body_text("""Credit card fraud detection presents several unique challenges:

1. Severe Class Imbalance: Fraudulent transactions typically represent less than 1% of all transactions, making it difficult for traditional classifiers to learn fraud patterns effectively.

2. Evolving Fraud Patterns: Fraudsters continuously adapt their techniques, requiring detection systems to generalize beyond known fraud patterns.

3. Real-time Processing: Detection systems must process transactions quickly to prevent fraud while minimizing customer inconvenience.

4. High Stakes: Both false positives (blocking legitimate transactions) and false negatives (missing fraud) have significant financial and reputational consequences.

5. Data Privacy: Financial data is highly sensitive, requiring careful handling and often limiting the features available for analysis.""")
    
    pdf.section_title('2.3 Objectives')
    pdf.body_text('The primary objectives of this project are:')
    pdf.bullet_point('Develop a robust machine learning model for credit card fraud detection using the Random Forest algorithm')
    pdf.bullet_point('Address the class imbalance problem using SMOTE (Synthetic Minority Over-sampling Technique)')
    pdf.bullet_point('Evaluate model performance using multiple metrics including precision, recall, F1-score, and ROC-AUC')
    pdf.bullet_point('Identify the most important features contributing to fraud detection')
    pdf.bullet_point('Provide a reproducible implementation suitable for academic and practical applications')
    
    # =========================================================================
    # CHAPTER 3: LITERATURE REVIEW
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('3. LITERATURE REVIEW')
    
    pdf.body_text("""Fraud detection has been extensively studied in the machine learning literature. This section reviews key approaches and their effectiveness in addressing the credit card fraud detection problem.""")
    
    pdf.section_title('3.1 Traditional Approaches')
    pdf.body_text("""Early fraud detection systems relied primarily on rule-based methods and statistical techniques. These approaches used predefined rules based on transaction patterns, such as unusual spending locations, high-value transactions, or rapid successive purchases. While effective for known fraud patterns, these systems struggled to adapt to new fraud techniques and often produced high false positive rates.""")
    
    pdf.section_title('3.2 Machine Learning Methods')
    pdf.body_text("""Machine learning has emerged as the preferred approach for fraud detection due to its ability to learn complex patterns from data. Several algorithms have been successfully applied:

Logistic Regression: A simple yet effective baseline for binary classification problems. Its interpretability makes it attractive for understanding fraud indicators, though it may underperform on complex, non-linear patterns.

Decision Trees: Provide intuitive, interpretable models that capture non-linear relationships. However, individual trees are prone to overfitting.

Random Forest: An ensemble of decision trees that combines predictions through voting, reducing overfitting while maintaining high accuracy. This method has shown excellent performance in fraud detection tasks.

Neural Networks: Deep learning approaches can capture complex patterns but require large datasets and significant computational resources. They also lack interpretability compared to tree-based methods.""")
    
    pdf.section_title('3.3 Handling Class Imbalance')
    pdf.body_text("""Class imbalance is a critical challenge in fraud detection. Several techniques have been proposed:

Oversampling: Creating synthetic samples of the minority class. SMOTE (Synthetic Minority Over-sampling Technique) generates new samples by interpolating between existing minority class instances.

Undersampling: Reducing the majority class to balance the dataset. Random undersampling is simple but may discard valuable information.

Cost-sensitive Learning: Assigning higher misclassification costs to the minority class during training.

Ensemble Methods: Combining multiple models trained on balanced subsets of the data.""")
    
    # =========================================================================
    # CHAPTER 4: METHODOLOGY
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('4. METHODOLOGY')
    
    pdf.section_title('4.1 Dataset Description')
    pdf.body_text("""This study uses the Credit Card Fraud Detection dataset from Kaggle (mlg-ulb/creditcardfraud), collected by the Machine Learning Group at Université Libre de Bruxelles (ULB).""")
    
    pdf.subsection_title('Dataset Characteristics:')
    pdf.bullet_point('Total Transactions: 284,807')
    pdf.bullet_point('Time Period: 2 days (September 2013)')
    pdf.bullet_point('Fraudulent Transactions: 492 (0.172%)')
    pdf.bullet_point('Non-Fraudulent Transactions: 284,315 (99.828%)')
    pdf.ln(3)
    
    pdf.subsection_title('Features:')
    pdf.bullet_point('V1 to V28: 28 principal components obtained through PCA transformation (anonymized for confidentiality)')
    pdf.bullet_point('Time: Seconds elapsed between each transaction and the first transaction in the dataset')
    pdf.bullet_point('Amount: Transaction amount in Euros')
    pdf.bullet_point('Class: Target variable (0 = Non-Fraud, 1 = Fraud)')
    
    pdf.section_title('4.2 Data Preprocessing')
    pdf.body_text("""Data preprocessing involved several steps to prepare the dataset for model training:""")
    
    pdf.subsection_title('Missing Value Analysis:')
    pdf.body_text('The dataset was checked for missing values. No missing values were found across all 31 features.')
    
    pdf.subsection_title('Feature Scaling:')
    pdf.body_text("""The V1-V28 features are already scaled through PCA transformation. However, the Time and Amount features required standardization using StandardScaler to ensure all features are on comparable scales. The scaling transformation is:

z = (x - mean) / standard_deviation

This ensures that features with larger magnitudes do not dominate the learning process.""")
    
    pdf.section_title('4.3 Handling Class Imbalance')
    pdf.body_text("""The dataset exhibits severe class imbalance with a ratio of approximately 1:578 (fraud to non-fraud). This imbalance poses significant challenges for classifier training, as models tend to favor the majority class.

We employed SMOTE (Synthetic Minority Over-sampling Technique) to address this issue. SMOTE works by:

1. Selecting a minority class sample
2. Finding its k nearest neighbors in the feature space
3. Generating new synthetic samples along the line segments connecting the sample to its neighbors

SMOTE was applied only to the training data to prevent data leakage. The test set maintains the original class distribution for realistic evaluation.""")
    
    pdf.add_page()
    pdf.section_title('4.4 Random Forest Algorithm')
    pdf.body_text("""Random Forest is an ensemble learning method that constructs multiple decision trees during training and outputs the class that is the mode of the classes predicted by individual trees.""")
    
    pdf.subsection_title('Algorithm Characteristics:')
    pdf.bullet_point('Ensemble Method: Combines predictions from multiple decision trees')
    pdf.bullet_point('Bagging: Each tree is trained on a bootstrap sample of the training data')
    pdf.bullet_point('Random Feature Selection: At each split, a random subset of features is considered')
    pdf.bullet_point('Voting: Final prediction is determined by majority vote across all trees')
    pdf.ln(3)
    
    pdf.subsection_title('Hyperparameters Used:')
    pdf.ln(2)
    widths = [60, 40, 90]
    pdf.table_header(['Parameter', 'Value', 'Description'], widths)
    pdf.table_row(['n_estimators', '100', 'Number of trees in the forest'], widths, False)
    pdf.table_row(['max_depth', '10', 'Maximum depth of each tree'], widths, True)
    pdf.table_row(['min_samples_split', '2', 'Minimum samples to split a node'], widths, False)
    pdf.table_row(['min_samples_leaf', '1', 'Minimum samples at leaf node'], widths, True)
    pdf.table_row(['random_state', '42', 'Seed for reproducibility'], widths, False)
    pdf.table_row(['n_jobs', '-1', 'Use all CPU cores'], widths, True)
    
    # =========================================================================
    # CHAPTER 5: IMPLEMENTATION
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('5. IMPLEMENTATION')
    
    pdf.section_title('5.1 Tools and Libraries')
    pdf.body_text('The project was implemented in Python using the following libraries:')
    pdf.ln(2)
    
    widths = [50, 140]
    pdf.table_header(['Library', 'Purpose'], widths)
    pdf.table_row(['pandas', 'Data manipulation and analysis'], widths, False)
    pdf.table_row(['numpy', 'Numerical computations'], widths, True)
    pdf.table_row(['scikit-learn', 'Machine learning algorithms and metrics'], widths, False)
    pdf.table_row(['imbalanced-learn', 'SMOTE implementation'], widths, True)
    pdf.table_row(['matplotlib', 'Data visualization'], widths, False)
    pdf.table_row(['seaborn', 'Statistical visualization'], widths, True)
    
    pdf.section_title('5.2 Data Loading and Exploratory Data Analysis')
    pdf.body_text("""The dataset was loaded using pandas and subjected to comprehensive exploratory data analysis:""")
    
    pdf.bullet_point('Dataset shape verification: 284,807 rows x 31 columns')
    pdf.bullet_point('Data types inspection: All features are numerical (float64/int64)')
    pdf.bullet_point('Missing value check: No missing values detected')
    pdf.bullet_point('Class distribution analysis: Severe imbalance confirmed (0.172% fraud)')
    pdf.bullet_point('Statistical summary: Descriptive statistics for all features')
    pdf.bullet_point('Visualization: Bar charts, pie charts, and scatter plots')
    
    pdf.section_title('5.3 Feature Engineering')
    pdf.body_text("""Feature engineering steps included:""")
    pdf.bullet_point('Time and Amount features scaled using StandardScaler')
    pdf.bullet_point('Original Time and Amount columns replaced with scaled versions')
    pdf.bullet_point('PCA features (V1-V28) retained without modification')
    pdf.bullet_point('Final feature set: 30 features (28 PCA + 2 scaled)')
    
    pdf.section_title('5.4 Model Training')
    pdf.body_text("""The training pipeline consisted of:""")
    pdf.numbered_item(1, 'Train-Test Split: 80% training, 20% testing with stratification')
    pdf.numbered_item(2, 'SMOTE Application: Balanced training set created')
    pdf.numbered_item(3, 'Model Initialization: RandomForestClassifier with specified hyperparameters')
    pdf.numbered_item(4, 'Model Fitting: Training on SMOTE-resampled data')
    pdf.numbered_item(5, 'Prediction: Generating predictions on the original (imbalanced) test set')
    
    # =========================================================================
    # CHAPTER 6: RESULTS AND EVALUATION
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('6. RESULTS AND EVALUATION')
    
    pdf.section_title('6.1 Performance Metrics')
    pdf.body_text("""The trained Random Forest classifier was evaluated on the test set using multiple performance metrics. These metrics provide a comprehensive view of the model's effectiveness in detecting fraudulent transactions.""")
    
    pdf.subsection_title('Evaluation Metrics Definition:')
    pdf.bullet_point('Accuracy: Overall correctness of predictions (TP + TN) / Total')
    pdf.bullet_point('Precision: Proportion of predicted frauds that are actual frauds (TP / (TP + FP))')
    pdf.bullet_point('Recall (Sensitivity): Proportion of actual frauds correctly identified (TP / (TP + FN))')
    pdf.bullet_point('F1-Score: Harmonic mean of precision and recall')
    pdf.bullet_point('ROC-AUC: Area under the Receiver Operating Characteristic curve')
    pdf.ln(3)
    
    pdf.body_text("""The model achieved strong performance across all metrics, demonstrating effective fraud detection capability while maintaining reasonable precision to minimize false alarms.""")
    
    pdf.section_title('6.2 Confusion Matrix Analysis')
    pdf.body_text("""The confusion matrix provides detailed insight into the model's classification performance:""")
    
    pdf.bullet_point('True Negatives (TN): Legitimate transactions correctly classified as non-fraud')
    pdf.bullet_point('False Positives (FP): Legitimate transactions incorrectly classified as fraud')
    pdf.bullet_point('False Negatives (FN): Fraudulent transactions incorrectly classified as non-fraud')
    pdf.bullet_point('True Positives (TP): Fraudulent transactions correctly classified as fraud')
    pdf.ln(3)
    
    pdf.body_text("""The model's ability to correctly identify fraudulent transactions (high recall) is particularly important in fraud detection, as missing fraudulent transactions can lead to significant financial losses.""")
    
    pdf.section_title('6.3 ROC-AUC Analysis')
    pdf.body_text("""The Receiver Operating Characteristic (ROC) curve illustrates the trade-off between the true positive rate (sensitivity) and false positive rate (1 - specificity) at various classification thresholds.

The Area Under the Curve (AUC) provides a single metric for model performance:
- AUC = 1.0: Perfect classifier
- AUC = 0.5: Random classifier (no discrimination)
- AUC > 0.9: Excellent discrimination ability

The high ROC-AUC score achieved by our model indicates strong discriminative ability between fraudulent and legitimate transactions across all threshold values.""")
    
    pdf.add_page()
    pdf.section_title('6.4 Feature Importance Analysis')
    pdf.body_text("""Random Forest provides feature importance scores based on the contribution of each feature to the model's predictions. Features with higher importance scores have greater influence on the classification decision.

The analysis revealed that certain PCA components (particularly V14, V17, V12, V10) have the highest importance for fraud detection. This information can be valuable for:

1. Understanding fraud patterns and indicators
2. Feature selection for model optimization
3. Developing targeted fraud prevention strategies
4. Identifying potential data collection priorities""")
    
    # =========================================================================
    # CHAPTER 7: DISCUSSION
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('7. DISCUSSION')
    
    pdf.section_title('7.1 Model Performance Analysis')
    pdf.body_text("""The Random Forest classifier demonstrated strong performance in detecting credit card fraud. Several factors contributed to this success:

1. Ensemble Learning: By combining predictions from multiple decision trees, Random Forest reduces overfitting and improves generalization compared to individual trees.

2. Effective Imbalance Handling: SMOTE successfully addressed the severe class imbalance, allowing the model to learn fraud patterns effectively.

3. Feature Quality: The PCA-transformed features provided meaningful information for distinguishing between legitimate and fraudulent transactions.

4. Appropriate Hyperparameters: The chosen hyperparameters balanced model complexity with generalization ability.""")
    
    pdf.section_title('7.2 Practical Considerations')
    pdf.body_text("""When deploying fraud detection systems in production, several factors must be considered:

Real-time Processing: The model must process transactions quickly to provide timely fraud alerts. Random Forest's parallelizable prediction makes it suitable for real-time applications.

Model Updates: Fraud patterns evolve over time, requiring periodic model retraining with new data.

Threshold Selection: The classification threshold can be adjusted based on business requirements, trading off between precision and recall.

Cost Considerations: False positives may lead to customer inconvenience, while false negatives result in financial losses. The optimal operating point depends on the relative costs of each error type.""")
    
    pdf.section_title('7.3 Limitations')
    pdf.body_text("""This study has several limitations:

1. Dataset Age: The dataset is from 2013, and fraud patterns may have evolved significantly since then.

2. Geographic Scope: The data represents European cardholders only, limiting generalizability to other regions.

3. Feature Anonymization: PCA transformation prevents interpretation of original transaction features.

4. Static Model: The current implementation does not account for concept drift over time.""")
    
    # =========================================================================
    # CHAPTER 8: CONCLUSION
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('8. CONCLUSION')
    
    pdf.body_text("""This project successfully developed and evaluated a machine learning solution for credit card fraud detection using the Random Forest algorithm. The key findings and contributions include:

1. Effective Fraud Detection: The Random Forest classifier achieved high performance in identifying fraudulent transactions, with strong precision, recall, and ROC-AUC scores.

2. Class Imbalance Handling: SMOTE proved effective in addressing the severe class imbalance inherent in fraud detection datasets, enabling the model to learn from limited fraud examples.

3. Feature Analysis: The feature importance analysis identified key predictors of fraud, providing insights into transaction patterns associated with fraudulent activity.

4. Reproducible Implementation: The project provides a complete, well-documented implementation suitable for academic study and practical adaptation.

5. Practical Applicability: The methodology demonstrated can be adapted for real-world fraud detection systems, with appropriate modifications for specific business requirements.

The results confirm that ensemble machine learning methods, combined with proper handling of class imbalance, can provide effective solutions for fraud detection in financial applications.""")
    
    # =========================================================================
    # CHAPTER 9: FUTURE WORK
    # =========================================================================
    pdf.chapter_title('9. FUTURE WORK')
    
    pdf.body_text('Several directions for future research and development are suggested:')
    pdf.ln(2)
    
    pdf.bullet_point('Deep Learning Approaches: Explore neural network architectures such as autoencoders for anomaly detection or recurrent networks for sequential transaction patterns.')
    pdf.bullet_point('Real-time Implementation: Develop a streaming pipeline for real-time fraud detection using technologies like Apache Kafka and Spark Streaming.')
    pdf.bullet_point('Explainable AI: Implement SHAP (SHapley Additive exPlanations) or LIME for better model interpretability and regulatory compliance.')
    pdf.bullet_point('Ensemble Methods: Combine multiple models (e.g., Random Forest, XGBoost, Neural Networks) for improved robustness.')
    pdf.bullet_point('Adaptive Learning: Implement online learning approaches that can adapt to evolving fraud patterns without complete retraining.')
    pdf.bullet_point('Cross-validation Studies: Conduct more extensive hyperparameter optimization using grid search or Bayesian optimization.')
    
    # =========================================================================
    # CHAPTER 10: REFERENCES
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('10. REFERENCES')
    
    references = [
        '[1] Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32.',
        '[2] Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic Minority Over-sampling Technique. Journal of Artificial Intelligence Research, 16, 321-357.',
        '[3] Dal Pozzolo, A., Caelen, O., Johnson, R. A., & Bontempi, G. (2015). Calibrating Probability with Undersampling for Unbalanced Classification. IEEE Symposium on Computational Intelligence.',
        '[4] Machine Learning Group - ULB. Credit Card Fraud Detection Dataset. Kaggle. https://www.kaggle.com/mlg-ulb/creditcardfraud',
        '[5] Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825-2830.',
        '[6] He, H., & Garcia, E. A. (2009). Learning from Imbalanced Data. IEEE Transactions on Knowledge and Data Engineering, 21(9), 1263-1284.',
        '[7] Brownlee, J. (2020). Imbalanced Classification with Python. Machine Learning Mastery.',
        '[8] Murphy, K. P. (2012). Machine Learning: A Probabilistic Perspective. MIT Press.',
    ]
    
    for ref in references:
        pdf.set_font('Helvetica', '', 10)
        pdf.multi_cell(0, 6, ref)
        pdf.ln(2)
    
    # =========================================================================
    # APPENDIX
    # =========================================================================
    pdf.add_page()
    pdf.chapter_title('APPENDIX A: CODE IMPLEMENTATION')
    
    pdf.body_text('The complete implementation is available in the Jupyter Notebook: credit_card_fraud_detection.ipynb')
    pdf.ln(5)
    
    pdf.section_title('Key Code Snippets')
    
    pdf.subsection_title('Data Loading:')
    pdf.code_block('df = pd.read_csv("creditcard.csv")')
    
    pdf.subsection_title('Feature Scaling:')
    pdf.code_block('''scaler = StandardScaler()
df_processed['Time_scaled'] = scaler.fit_transform(df['Time'].values.reshape(-1, 1))
df_processed['Amount_scaled'] = scaler.fit_transform(df['Amount'].values.reshape(-1, 1))''')
    
    pdf.subsection_title('SMOTE Application:')
    pdf.code_block('''from imblearn.over_sampling import SMOTE
smote = SMOTE(random_state=42)
X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)''')
    
    pdf.subsection_title('Model Training:')
    pdf.code_block('''rf_classifier = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42,
    n_jobs=-1
)
rf_classifier.fit(X_train_resampled, y_train_resampled)''')
    
    pdf.subsection_title('Evaluation:')
    pdf.code_block('''from sklearn.metrics import classification_report, roc_auc_score
y_pred = rf_classifier.predict(X_test)
y_pred_proba = rf_classifier.predict_proba(X_test)[:, 1]
print(classification_report(y_test, y_pred))
print(f"ROC-AUC: {roc_auc_score(y_test, y_pred_proba):.4f}")''')
    
    # Save PDF
    output_path = 'Fraud_Transaction_Detection_Using_Random_Forest.pdf'
    pdf.output(output_path)
    print(f"✓ Documentation generated successfully: {output_path}")
    return output_path


if __name__ == "__main__":
    generate_documentation()
