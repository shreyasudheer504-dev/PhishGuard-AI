# PhishGuard AI – Notebook Cell Explanation

This document provides a short description of each cell in the `PhishGuard_AI.ipynb` notebook.

## Cells 1–40: Project Setup and Initial Dataset Analysis

1. Mounts Google Drive to access project files.
2. Creates the PhishGuard AI project folders in Google Drive.
3. Mounts Google Drive again.
4. Lists the folders available in Google Drive.
5. Displays the contents of the PhishGuard AI project folder.
6. Lists the files available in the Dataset folder.
7. Loads the phishing dataset into a Pandas DataFrame.
8. Displays the dataset dimensions, column names, and data types.
9. Checks for missing values in the dataset.
10. Checks for duplicate records.
11. Displays the distribution of phishing and legitimate URLs.
12. Shows the statistical summary of numerical columns.
13. Imports visualization libraries and sets the plotting style.
14. Visualizes the distribution of phishing and legitimate websites.
15. Displays the distribution of URL lengths.
16. Compares HTTPS usage across website classes.
17. Generates a correlation heatmap for numerical features and the target.
18. Displays detailed URL length statistics.
19. Shows the correlation between individual features and the target.
20. Visualizes feature correlations with the target variable.
21. Compares URL lengths between phishing and legitimate websites.
22. Defines the URL-related features in the dataset.
23. Defines the webpage-related features in the dataset.
24. Identifies the dataset's identifier columns.
25. Separates the remaining features from the classified columns.
26. Displays the remaining features and their data types.
27. Selects the initial URL-only candidate features.
28. Creates a separate feature dataset for the URL-only experiment.
29. Displays the target labels and their distribution.
30. Checks the number of duplicate and unique URLs.
31. Identifies URLs that have conflicting target labels.
32. Checks for missing and infinite values in the URL feature dataset.
33. Performs another validation of missing and infinite values.
34. Checks the number of unique and repeated domains.
35. Identifies domains associated with multiple labels.
36. Displays examples of domains with conflicting labels.
37. Examines the label distribution of conflicting domains.
38. Displays the most frequently repeated domains.
39. Repeats the domain frequency analysis.
40. Summarizes repeated URL records and domain frequencies.

## Cells 41–80: URL Feature Analysis and Validation

41. Separates numerical and categorical columns.
42. Displays statistical summaries of URL-related features.
43. Displays the ten URLs with the greatest lengths.
44. Displays URLs containing the highest number of digits.
45. Displays URLs containing the highest number of special characters.
46. Displays URLs with the highest number of obfuscated characters.
47. Displays URLs with the highest number of subdomains.
48. Examines URLs that use IP addresses as domains.
49. Compares HTTP and HTTPS usage across website classes.
50. Displays phishing and legitimate URL counts for different TLDs.
51. Compares phishing and legitimate percentages across TLDs.
52. Identifies records containing numeric TLD values.
53. Checks whether numeric TLD records are identified as IP domains.
54. Examines textual TLD values for non-IP domains.
55. Identifies frequently occurring and rare TLD values.
56. Compares URL similarity and TLD legitimacy scores across labels.
57. Checks whether each TLD has consistent legitimacy probability values.
58. Creates a mapping between TLDs and their legitimacy probability values.
59. Compares TLD legitimacy scores with actual legitimate URL rates.
60. Compares character continuation rates across target labels.
61. Compares URL character probability values across target labels.
62. Checks whether identical URLs have consistent URL character probability values.
63. Displays URLs with inconsistent URL character probability values.
64. Examines all records belonging to one inconsistent URL.
65. Checks the consistency of character continuation rates for identical URLs.
66. Identifies URLs associated with conflicting target labels.
67. Defines the final candidate list of URL-related features.
68. Creates the feature matrix and target variable for analysis.
69. Parses sample URLs into their scheme, hostname, and path components.
70. Examines complex URLs containing suspicious structural characteristics.
71. Checks whether extracted hostnames are IP addresses or domain names.
72. Checks URL formatting and consistency.
73. Identifies URLs containing non-ASCII characters.
74. Examines the parsed components of non-ASCII URLs.
75. Compares dataset URL lengths with actual URL string lengths.
76. Checks whether trailing slashes explain URL length differences.
77. Examines unusual URL length mismatches.
78. Compares different URL length measurements for selected records.
79. Validates domain lengths using extracted hostnames.
80. Examines records with mismatched domain lengths.

## Cells 81–120: Detailed URL Feature Investigation

81. Creates a function to detect IP addresses from URLs.
82. Examines mismatches in IP address detection.
83. Validates TLD lengths using extracted hostnames.
84. Examines records with mismatched TLD lengths.
85. Creates a function to calculate the number of subdomains.
86. Examines mismatches in subdomain counts.
87. Displays obfuscation feature distributions across target labels.
88. Examines sample obfuscated URLs and their encoded sequences.
89. Compares dataset obfuscation counts with calculated encoded sequences.
90. Identifies records with mismatched obfuscation counts.
91. Displays URL previews for unmatched obfuscation records.
92. Examines individual URLs with different obfuscation counts.
93. Calculates the number of alphabetic characters in URLs.
94. Compares calculated letter counts with dataset values.
95. Tests letter-count calculations after removing URL protocols and `www`.
96. Compares the alternative letter-count calculation across the dataset.
97. Examines unusual letter-count mismatches.
98. Calculates the number of digits in each URL.
99. Identifies records with mismatched digit counts.
100. Examines selected records with unusual digit-count differences.
101. Counts the digit characters in the selected URL.
102. Compares calculated digit ratios with dataset values.
103. Tests an alternative digit ratio calculation using URL length.
104. Examines records with mismatched digit ratios.
105. Calculates the number of equals signs in each URL.
106. Identifies URLs with mismatched equals-sign counts.
107. Displays individual URLs with equals-sign count differences.
108. Investigates possible reasons for equals-sign count mismatches.
109. Calculates the number of question marks in each URL.
110. Identifies URLs with mismatched question-mark counts.
111. Calculates the number of ampersands in each URL.
112. Identifies URLs with mismatched ampersand counts.
113. Displays URL previews for ampersand mismatch records.
114. Examines individual URLs with different ampersand counts.
115. Checks whether URLs contain Markdown-style formatting.
116. Inspects the formatting of a selected URL.
117. Displays the character codes of a selected URL.
118. Examines a URL containing an unusual ampersand count.
119. Summarizes and compares ampersand count mismatches.
120. Displays the distribution of other special characters in URLs.

## Cells 121–160: Feature Investigation and Feature Extraction

121. Counts the frequency of special characters found in URLs.
122. Examines individual special characters in sample URLs.
123. Counts selected special characters in sample URLs.
124. Compares special-character counts after removing URL protocols and `www`.
125. Calculates special-character counts for the complete dataset.
126. Displays URLs with mismatched special-character counts.
127. Compares special-character frequencies in matching and mismatching URLs.
128. Examines the differences in special-character counts.
129. Compares calculated special-character ratios with dataset values.
130. Tests an alternative special-character ratio formula.
131. Compares calculated letter ratios with dataset values.
132. Displays records with mismatched letter ratios.
133. Tests a truncated letter ratio calculation.
134. Displays statistical information about character continuation rates.
135. Displays URLs with the lowest character continuation rates.
136. Tests a method for calculating consecutive identical characters.
137. Tests a method for calculating consecutive alphanumeric characters.
138. Examines correlations between character continuation rates and URL features.
139. Displays URLs identified as obfuscated in the dataset.
140. Compares dataset obfuscation labels with calculated encoded sequences.
141. Compares obfuscated character counts with encoded sequence counts.
142. Validates obfuscation ratios using URL lengths.
143. Displays records with mismatched obfuscation ratios.
144. Compares letter counts before and after removing URL protocols and `www`.
145. Examines differences between dataset and calculated letter counts.
146. Displays information about the selected URL feature candidates.
147. Visualizes correlations between URL-related features.
148. Identifies pairs of highly correlated URL features.
149. Calculates correlations between individual features and the target.
150. Compares average URL feature values across phishing and legitimate classes.
151. Creates the working dataset containing URLs and target labels.
152. Defines an initial function to extract URL-based features.
153. Updates the URL feature extraction function.
154. Refines the URL feature extraction function.
155. Adds special-character-related feature extraction.
156. Finalizes another version of the URL feature extraction function.
157. Extracts URL features and converts them into a DataFrame.
158. Performs URL feature extraction across the complete dataset.
159. Saves the extracted feature dataset to Google Drive.
160. Validates the processed dataset for dimensions, data types, missing values, and infinite values.

## Cells 161–204: Data Preparation, Model Training and Evaluation

161. Combines extracted features with URLs and checks for duplicate URLs with conflicting labels.
162. Removes duplicate URLs while keeping the first occurrence.
163. Splits the dataset into training and testing sets using stratified sampling.
164. Scales the training and testing feature values using StandardScaler.
165. Trains and evaluates a Logistic Regression model.
166. Trains and evaluates a Decision Tree model.
167. Trains and evaluates a Random Forest model.
168. Trains and evaluates a Support Vector Machine model.
169. Compares the performance metrics of the trained models.
170. Displays the feature importance scores from the Random Forest model.
171. Tests Random Forest performance after removing the HTTPS feature.
172. Creates a domain-separated training and testing split.
173. Trains and evaluates Random Forest using the domain-separated split.
174. Evaluates a Random Forest model without the HTTPS feature using domain separation.
175. Displays the confusion matrix and examines prediction errors.
176. Saves the initial trained model and its feature column information.
177. Loads the saved model and defines a function to predict URL classifications.
178. Tests the prediction function using an example URL.
179. Sets up a nearest-neighbor analysis to examine similar training records.
180. Displays training examples that are similar to a selected URL.
181. Examines the voting results from individual Random Forest trees.
182. Tests a URL using the model trained without the HTTPS feature.
183. Tests the model with multiple normal and suspicious URLs.
184. Tests different URL paths using the same hostname.
185. Compares extracted features from URLs sharing the same hostname.
186. Inspects the source code of the URL feature extraction function.
187. Defines a helper function to inspect URL components.
188. Defines the final V2 feature extraction function using 15 URL features.
189. Tests the V2 feature extraction function using example URLs.
190. Creates the V2 modeling dataset using the extracted URL features.
191. Splits the V2 dataset using domain-separated training and testing data.
192. Trains and evaluates the final V2 Random Forest model.
193. Tests the V2 model using example URLs.
194. Displays V2 feature importance and grouped feature contributions.
195. Compares V2 feature values between phishing and legitimate URLs.
196. Investigates patterns in URL path-related features.
197. Trains a model after removing path-related features.
198. Tests URLs using the model without path features.
199. Examines feature importance in the model without path features.
200. Performs nearest-neighbor analysis using the model without path features.
201. Trains another model after removing path and query features.
202. Compares the full V2 model with the models that exclude path and query features.
203. Saves the final V2 Random Forest model and its feature column information.
204. Empty cell – no code or output is present.

---

**Note:** The notebook contains 204 cells. The descriptions follow the order of the uploaded notebook and briefly state the purpose of each cell.
