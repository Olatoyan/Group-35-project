# User Guide - Sports Statistics Calculator and Performance Analyzer

## 📖 Table of Contents

1. [Getting Started](#getting-started)
2. [Basic Usage](#basic-usage)
3. [Advanced Features](#advanced-features)
4. [Data Preparation](#data-preparation)
5. [Understanding Reports](#understanding-reports)
6. [Troubleshooting](#troubleshooting)
7. [FAQ](#faq)

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system
- Basic familiarity with command-line interfaces
- CSV files with sports data (or use sample data)

### Installation Steps

1. **Download the Application**

   - Ensure all project files are in the same directory
   - Verify you have `sports_analyzer.py` and `test_sports_analyzer.py`

2. **Verify Python Installation**

   ```bash
   python --version
   ```

   Should show Python 3.8 or higher.

3. **Test the Installation**
   ```bash
   python sports_analyzer.py --help
   ```
   This should display the help menu with all available options.

## 📋 Basic Usage

### Step 1: Create Sample Data

If you don't have your own data, start with sample data:

```bash
python sports_analyzer.py --create-sample
```

This creates two files:

- `sample_players.csv` - Player statistics
- `sample_games.csv` - Match results

### Step 2: Generate Your First Report

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --league-report
```

### Step 3: Explore Team Analysis

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --team-report "Arsenal"
```

## 🔧 Advanced Features

### 1. League Table Analysis

Generate a comprehensive league table with rankings:

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --league-report
```

**What you'll see:**

- Complete league table with rankings
- Team statistics (wins, draws, losses, points)
- Goal differences and scoring statistics
- Top performers list
- Scoring trends analysis

### 2. Team Performance Reports

Analyze specific team performance:

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --team-report "Chelsea"
```

**Report includes:**

- Match statistics (games played, wins, draws, losses)
- Scoring statistics (goals for/against, goal difference)
- Performance analysis and insights
- Strategic recommendations

### 3. Player Rankings

Find the best performing players:

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --top-players 10
```

**Shows:**

- Top N players by performance score
- Individual statistics (goals, assists, etc.)
- Performance metrics and rankings

### 4. Scoring Trends Analysis

Analyze scoring patterns across the league:

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --scoring-trends
```

**Provides:**

- Average goals per game
- Home vs away scoring patterns
- Highest and lowest scoring games
- Statistical analysis of scoring trends

### 5. Prediction Reports

Get strategic insights and predictions:

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --prediction-report
```

**Includes:**

- League standings predictions
- Scoring predictions
- Strategic recommendations for teams
- Performance insights

## 📊 Data Preparation

### Creating Your Own CSV Files

#### Players CSV File

Create a file named `players.csv` with the following structure:

```csv
name,team,position,games_played,goals_scored,assists,minutes_played,yellow_cards,red_cards,shots_on_target,total_shots,pass_accuracy,tackles,interceptions
John Smith,Arsenal,Forward,15,12,5,1350,2,0,25,35,85.5,8,12
Mike Johnson,Chelsea,Midfielder,18,8,12,1620,3,0,18,28,88.2,45,23
```

**Required Fields:**

- `name`: Player's full name
- `team`: Team name (must match team names in games file)
- `position`: Player position (Forward, Midfielder, Defender, etc.)

**Optional Fields:**

- `games_played`: Number of games (default: 0)
- `goals_scored`: Goals scored (default: 0)
- `assists`: Assists provided (default: 0)
- `pass_accuracy`: Pass accuracy percentage 0-100 (default: 0.0)
- And more... (see full documentation)

#### Games CSV File

Create a file named `games.csv` with the following structure:

```csv
date,home_team,away_team,home_score,away_score,home_possession,away_possession,home_shots,away_shots,home_shots_on_target,away_shots_on_target,home_corners,away_corners,home_fouls,away_fouls,home_yellow_cards,away_yellow_cards,home_red_cards,away_red_cards
2024-01-15,Arsenal,Chelsea,2,1,55.0,45.0,12,8,6,3,7,4,12,15,2,3,0,0
2024-01-20,Manchester United,Liverpool,1,2,48.0,52.0,10,14,4,7,5,8,14,11,3,2,0,1
```

**Required Fields:**

- `date`: Game date (YYYY-MM-DD format)
- `home_team`: Home team name
- `away_team`: Away team name
- `home_score`: Home team score
- `away_score`: Away team score

**Optional Fields:**

- `home_possession` / `away_possession`: Must total 100% (default: 50.0 each)
- `home_shots` / `away_shots`: Total shots (default: 0)
- And more... (see full documentation)

### Data Validation Rules

#### Player Data Rules:

- `games_played` must be ≥ 0
- `goals_scored` must be ≥ 0
- `pass_accuracy` must be between 0 and 100
- All numeric fields must be valid numbers

#### Game Data Rules:

- `home_score` and `away_score` must be ≥ 0
- `home_possession` and `away_possession` must be between 0 and 100
- Total possession should equal 100% (with small tolerance for rounding)
- Team names must be consistent between players and games files

## 📈 Understanding Reports

### League Report Breakdown

```
================================================================================
LEAGUE ANALYSIS REPORT
================================================================================

LEAGUE TABLE:
Rank Team                 P   W   D   L  GF  GA   GD  Pts
------------------------------------------------------------
1    Arsenal              3   2   1   0   5   2    3    7
2    Chelsea              2   0   1   1   1   2   -1    1
3    Manchester United    2   0   0   2   1   3   -2    0
```

**Column Explanations:**

- **Rank**: Team position in league
- **Team**: Team name
- **P**: Games played
- **W**: Wins
- **D**: Draws
- **L**: Losses
- **GF**: Goals for (scored)
- **GA**: Goals against (conceded)
- **GD**: Goal difference (GF - GA)
- **Pts**: Points (3 for win, 1 for draw, 0 for loss)

### Team Report Breakdown

```
============================================================
TEAM PERFORMANCE REPORT: ARSENAL
============================================================

MATCH STATISTICS:
• Games Played: 3
• Wins: 2 (66.7%)
• Draws: 1
• Losses: 0
• Points: 7

SCORING STATISTICS:
• Goals For: 5
• Goals Against: 2
• Goal Difference: 3
• Total Goals Scored: 27
• Total Assists: 8
• Average Pass Accuracy: 83.8%

PERFORMANCE ANALYSIS:
• EXCELLENT PERFORMANCE: High win rate indicates strong team performance
• POSITIVE GOAL DIFFERENCE: Team is scoring more than conceding
```

### Performance Score Calculation

The application calculates a performance score for each player:

```
Performance Score = (Goals × 3) + (Assists × 2) + (Tackles × 0.5) +
                   (Interceptions × 0.5) + (Pass Accuracy × 0.1) -
                   (Yellow Cards × 0.5) - (Red Cards × 2)
```

**Example:**

- Player with 10 goals, 5 assists, 20 tackles, 15 interceptions, 85% pass accuracy, 2 yellow cards
- Score = (10×3) + (5×2) + (20×0.5) + (15×0.5) + (85×0.1) - (2×0.5) = 30 + 10 + 10 + 7.5 + 8.5 - 1 = 65

## 🚨 Troubleshooting

### Common Issues and Solutions

#### 1. "File not found" Error

**Problem:** `FileNotFoundError: Player data file not found: players.csv`

**Solution:**

- Check that the CSV file exists in the current directory
- Verify the file path is correct
- Use absolute paths if needed: `--players /full/path/to/players.csv`

#### 2. "Invalid data" Warnings

**Problem:** `Skipping invalid player row: ValueError`

**Solution:**

- Check CSV format and column headers
- Ensure numeric fields contain valid numbers
- Verify required fields are present
- Check data validation rules

#### 3. "No games found" Error

**Problem:** `Error: No games found for team: Arsenal`

**Solution:**

- Verify team names match exactly between players and games files
- Check for typos in team names
- Ensure the team has played games in the data

#### 4. Python Version Issues

**Problem:** `SyntaxError` or import errors

**Solution:**

- Verify Python version: `python --version`
- Ensure Python 3.8+ is installed
- Use `python3` instead of `python` if needed

#### 5. Permission Errors

**Problem:** `PermissionError` when creating files

**Solution:**

- Check write permissions in the directory
- Run with appropriate permissions
- Use a different directory with write access

### Data Validation Checklist

Before running the application, verify:

- [ ] CSV files have correct headers
- [ ] Team names are consistent between files
- [ ] Numeric fields contain valid numbers
- [ ] Required fields are not empty
- [ ] Date format is YYYY-MM-DD
- [ ] Possession percentages total 100%
- [ ] No negative values in appropriate fields

### Debug Mode

For detailed error information, check the log file:

```bash
cat sports_analyzer.log
```

The log file contains:

- Data loading information
- Validation warnings
- Error details
- Processing statistics

## ❓ FAQ

### Q: Can I use this for other sports?

**A:** The current version is designed for football/soccer. The data structure and calculations are specific to this sport, but the framework could be adapted for other sports.

### Q: How many teams and players can I analyze?

**A:** There's no practical limit. The application can handle hundreds of teams and thousands of players, limited only by your system's memory.

### Q: Can I export the results to other formats?

**A:** Currently, the application outputs to the console. You can redirect output to files:

```bash
python sports_analyzer.py --league-report > league_results.txt
```

### Q: How accurate are the predictions?

**A:** Predictions are based on statistical analysis of historical data. They provide insights but should not be used as the sole basis for betting or decision-making.

### Q: Can I modify the performance scoring formula?

**A:** Yes, you can modify the `performance_score` property in the `Player` class to adjust the scoring weights.

### Q: What if my data has different column names?

**A:** You'll need to modify the CSV loading code in the `DataProcessor` class to match your column names, or rename your columns to match the expected format.

### Q: How do I add new statistics or metrics?

**A:** You can extend the `Player` and `Game` classes to include additional fields, then update the analysis methods accordingly.

### Q: Can I run this on a schedule?

**A:** Yes, you can create scripts to run the application automatically and save results to files for regular analysis.

## 📞 Getting Help

If you encounter issues not covered in this guide:

1. **Check the log file** for detailed error information
2. **Run the test suite** to verify functionality: `python test_sports_analyzer.py`
3. **Review the help output**: `python sports_analyzer.py --help`
4. **Verify your data format** against the examples provided
5. **Check Python version** and system requirements

## 🎯 Best Practices

### Data Management

- Keep CSV files organized in a dedicated data directory
- Use consistent naming conventions for teams and players
- Regularly backup your data files
- Validate data before analysis

### Analysis Workflow

1. Start with sample data to understand the system
2. Prepare your data carefully following the format guidelines
3. Run basic reports first to verify data quality
4. Use multiple report types for comprehensive analysis
5. Save important results for future reference

### Performance Tips

- For large datasets, consider processing in batches
- Use appropriate file paths to avoid permission issues
- Monitor log files for processing information
- Clean and validate data before analysis

---

**Remember:** This application is designed for educational and analytical purposes. Always verify results and use multiple sources for important decisions.
