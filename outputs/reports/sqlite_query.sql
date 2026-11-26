SELECT COALESCE(borough, 'Unknown') AS borough,
               COUNT(*) AS request_count,
               ROUND(AVG(resolution_hours), 2) AS mean_resolution_hours
        FROM service_requests
        GROUP BY COALESCE(borough, 'Unknown')
        ORDER BY request_count DESC;
