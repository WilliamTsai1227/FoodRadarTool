這段程式碼使用了 LangChain 的 create_pandas_dataframe_agent。這是目前最適合的解法，因為它會自動將您的自然語言 Prompt 轉換為 Python Pandas 的程式碼來過濾 Dataframe，精準度比單純叫 LLM 閱讀全文高很多。

前置準備
請確保您的環境已安裝 Ollama 並下載了模型（如 llama3 或 mistral），並安裝 Python 套件：

Bash

pip install pandas langchain langchain-community langchain-experimental


程式運作原理：
Input: 您的 CSV 檔案。

Agent: LangChain Agent 會觀察 CSV 的欄位名稱（如 Name, Category）。

Reasoning: 當您輸入「找出火鍋店」，Ollama 會思考並生成類似 df[df['Name'].str.contains('鍋') | df['Category'] == '火鍋'] 的 Pandas 程式碼。

Output: 執行該程式碼並將結果回傳給您。

這樣您就不需要每次都改 Code，只需要改 prompt 字串即可完成複雜查詢。