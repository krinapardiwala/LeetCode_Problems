SELECT s.Score, count(distinct t.Score) AS `Rank`
FROM Scores s JOIN Scores t ON s.Score <= t.Score
GROUP BY s.Id
ORDER BY s.Score desc