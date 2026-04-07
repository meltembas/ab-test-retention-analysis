# Case Study: Statistically Validating the Cookie Cats A/B Test
**Author**: Meltem Baş
**Role**: Product Specialist Candidate

## The Dilemma
As a "Build-Measure-Learn" focused Product candidate, I wanted to mathematically demonstrate the life-cycle of a game feature release using real-world telemetry from the hit game *Cookie Cats*.

As players progress through the game, they encounter "gates" that force them to wait or make an in-app purchase. The design team tested moving the first gate from **Level 30** to **Level 40** to see if giving players a longer uninterrupted early session would increase long-term (Day-7) retention.

## The Experiment Data
The dataset contains a massive sample size of **90,189 real players**:
- **Control Group (gate_30)**: 44,700 players.
- **Test Group (gate_40)**: 45,489 players.

## The SQL Extraction
Before calculating significance, I had to extract and shape the raw user data into KPIs. I aggregated the metrics using SQLite:

```sql
SELECT 
    version as experiment_group,
    COUNT(userid) as total_users,
    SUM(CASE WHEN retention_1=1 THEN 1 ELSE 0 END) * 100.0 / COUNT(userid) as d1_retention_pct,
    SUM(CASE WHEN retention_7=1 THEN 1 ELSE 0 END) * 100.0 / COUNT(userid) as d7_retention_pct,
    AVG(sum_gamerounds) as avg_game_rounds
FROM player_metrics
GROUP BY version;
```

This revealed that Day-7 retention was **19.02%** for the Control group, but dropped to **18.20%** for the Test group. *However, we cannot trust raw percentages blindly. Differences could be statistical noise.*

## The Mathematical Validation
Due to my mathematical background, I used Python's `SciPy` to test statistical significance, verifying whether the 0.82% drop in retention was "real."

1. **Chi-Square for Categorical Variables**
   Because player retention is binary (Retained vs. Churned), I built a contingency matrix and executed a Chi-Square analysis. The resulting **p-value was 0.00160**, which falls securely below the rigorous 0.05 alpha threshold.
   
   *Data Science Result*: We can state with over 99% certitude that moving the gate *caused* the retention decrease.

## Final Product Decision
Do not implement the change. Keep the first gate at Level 30. 

While it feels counterintuitive to interrupt a player sooner, the mathematical telemetry shows that encountering a gate earlier forces the player to put the game down and take a break, establishing a healthy, sustainable playing cadence that brings them back on Day 7. Prolonging the initial play session to Level 40 burns the player out, causing lower overall retention.
