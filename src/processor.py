import ollama
import logging
import json

SYSTEM_PROMPT = """
You are a Senior Network Security Analyst. Your task is to audit network flow logs.
You will be given features like Flow Duration, Packet counts, and Ports.

ANALYSIS RULES:
1. Low Flow Duration with very high Flow Packets/s often indicates a DoS/DDoS attempt.
2. Destination Ports like 80 (HTTP) or 443 (HTTPS) are common, but high traffic on unusual ports might be a PortScan.
3. If Total Fwd Packets and Total Backward Packets are nearly identical and small, it's likely a standard handshake (Benign).

OUTPUT FORMAT:
- Reasoning: [One sentence explaining the logic based on the numbers]
- Confidence: [0.0 to 1.0]
- Final Label: [BENIGN or DDOS]
"""
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("processing_log.txt"), # Saves to this file
        logging.StreamHandler() # Also prints to console
    ]
)

def analyze_network_row(row):
    data_summary = (
        f"Dest Port: {row['Destination Port']}, "
        f"Duration: {row['Flow Duration']}ms, "
        f"Fwd Packets: {row['Total Fwd Packets']}, "
        f"Bwd Packets: {row['Total Backward Packets']}, "
        f"Packets/s: {row['Flow Packets/s']:.2f}"
    )

    try:
        response = ollama.chat(
            model='llama3',
            messages=[
                {'role': 'system', 'content': SYSTEM_PROMPT},
                {'role': 'user', 'content': f"Analyze this flow: {data_summary}"}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}"

# Re-run your loop
results = []
for index, row in df_mini.iterrows():
    analysis = analyze_network_row(row)
    results.append(analysis)
    logging.info(f"Successfully processed Row {index}")

df_mini['LLM_Analysis'] = results
df_mini.to_csv('security_analysis_results.csv', index=False)
logging.info("Analysis complete. Results saved to CSV.")