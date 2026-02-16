import pandas as pd
from langchain_community.llms import Ollama
from langchain_experimental.agents import create_pandas_dataframe_agent

def analyze_csv_with_ollama(csv_path, user_prompt):
    """
    讀取 CSV 並使用 Ollama 本地模型根據 Prompt 進行篩選或分析
    """
    try:
        # 1. 讀取 CSV (這裡加入了一些參數以避免格式錯誤)
        # on_bad_lines='skip' 會跳過格式爛掉的行，確保程式不崩潰
        df = pd.read_csv(csv_path, on_bad_lines='skip', encoding='utf-8')
        
        # 簡單清洗：移除完全空白的行
        df.dropna(how='all', inplace=True)
        
        print(f"成功讀取 CSV，共有 {len(df)} 筆資料。")

        # 2. 初始化本地 Ollama 模型
        # 建議使用 'llama3' 或 'mistral'，能力較強
        llm = Ollama(model="llama3", temperature=0)

        # 3. 建立 Pandas Agent
        # 這個 Agent 會自動理解 DataFrame 的結構並寫程式碼回答問題
        agent = create_pandas_dataframe_agent(
            llm, 
            df, 
            verbose=True, # 設為 True 可以看到模型在思考什麼(生成的 Python code)
            allow_dangerous_code=True # 允許執行生成的 pandas 程式碼
        )

        # 4. 執行 Prompt
        print(f"\n正在執行指令: '{user_prompt}' ...\n")
        result = agent.run(user_prompt)
        
        return result

    except Exception as e:
        return f"發生錯誤: {e}"

if __name__ == "__main__":
    # 設定 CSV 路徑
    csv_file = "google.csv"
    
    # 範例 Prompt 1：篩選火鍋
    prompt_hotpot = "請幫我篩選出所有類別是'火鍋'，或是店名包含'鍋'的餐廳，列出店名跟評分即可。"
    
    # 範例 Prompt 2：篩選中式
    prompt_chinese = "請列出所有賣'小籠包'或'烤鴨'的餐廳名稱。"

    # 執行 (您可以抽換這裡的 input)
    response = analyze_csv_with_ollama(csv_file, prompt_hotpot)
    
    print("\n=== 執行結果 ===\n")
    print(response)