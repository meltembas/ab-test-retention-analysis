import sqlite3
import pandas as pd
from scipy.stats import chi2_contingency

def run_analysis():
    print("Loading Real 'Cookie Cats' Data into SQLite...\n")
    try:
        df = pd.read_csv("ab_test_data.csv")
    except FileNotFoundError:
        print("Please run fetch_cookie_cats_dataset.py first.")
        return

    # --- 1. SQL Data Extraction ---
    conn = sqlite3.connect(":memory:")
    df.to_sql("player_metrics", conn, index=False)
    
    # We query the SQLite DB to demonstrate SQL capability
    query = """
        SELECT 
            version as experiment_group,
            COUNT(userid) as total_users,
            SUM(CASE WHEN retention_1=1 THEN 1 ELSE 0 END) * 100.0 / COUNT(userid) as d1_retention_pct,
            SUM(CASE WHEN retention_7=1 THEN 1 ELSE 0 END) * 100.0 / COUNT(userid) as d7_retention_pct,
            AVG(sum_gamerounds) as avg_game_rounds
        FROM player_metrics
        GROUP BY version;
    """
    
    print("--- KPI DASHBOARD (SQL EXTRACT) ---")
    sql_results = pd.read_sql_query(query, conn)
    print(sql_results.to_string(index=False))
    print("-" * 50)
    
    # --- 2. Statistical Significance Analysis (Chi-Square for Retention) ---
    print("\n--- STATISTICAL SIGNIFICANCE (DAY-7 RETENTION) ---")
    
    control_data = df[df["version"] == "gate_30"] # Control (Gate at 30)
    test_data = df[df["version"] == "gate_40"]    # Test (Gate at 40)
    
    # Contingency Table: [[Retained_D7, Churned_D7], [...]]
    c_retained = control_data["retention_7"].sum()
    c_churned = len(control_data) - c_retained
    
    t_retained = test_data["retention_7"].sum()
    t_churned = len(test_data) - t_retained
    
    contingency_table = [[c_retained, c_churned], [t_retained, t_churned]]
    
    chi2, p_val, dof, expected = chi2_contingency(contingency_table)
    
    print("Hypothesis: Moving the gate from Level 30 to Level 40 impacted Day-7 Retention.")
    print(f"P-Value: {p_val:.5f}")
    
    ALPHA = 0.05
    if p_val < ALPHA:
        print("Result: STATISTICALLY SIGNIFICANT (Reject the Null Hypothesis)")
        if t_retained/len(test_data) < c_retained/len(control_data):
            print("Conclusion: Moving the gate to Level 40 mathematically *hurt* retention. Keep it at Level 30.")
        else:
            print("Conclusion: Moving the gate to Level 40 mathematically *improved* retention. Roll it out.")
    else:
        print("Result: NOT STATISTICALLY SIGNIFICANT (Fail to Reject the Null Hypothesis)")
        print("Conclusion: The difference observed might be due to random chance.")

if __name__ == "__main__":
    run_analysis()
