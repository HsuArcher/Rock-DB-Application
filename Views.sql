DROP VIEW IF EXISTS ContentsView;

CREATE VIEW ContentsView AS
SELECT 
	rd.RoadName AS "Road",
	rd.Location As "Location",
    rg.RegionName AS "Region",
    
	COUNT(*) AS "Total",
	
    -- Counts grouped by time periods matching your spreadsheet layout
    COUNT(CASE WHEN p.PeriodName = 'Early Proterozoic' THEN 1 END) AS "Early Proterozoic",
    COUNT(CASE WHEN p.PeriodName = 'Middle Proterozoic' THEN 1 END) AS "Middle Proterozoic",
    COUNT(CASE WHEN p.PeriodName = 'Cambrian' THEN 1 END) AS "Cambrian",
    COUNT(CASE WHEN p.PeriodName = 'Devonian' THEN 1 END) AS "Devonian",
    COUNT(CASE WHEN p.PeriodName = 'Mississippian' THEN 1 END) AS "Mississippian",
    COUNT(CASE WHEN p.PeriodName = 'Pennsylvanian' THEN 1 END) AS "Pennsylvanian",
    COUNT(CASE WHEN p.PeriodName = 'Permian' THEN 1 END) AS "Permian",
    COUNT(CASE WHEN p.PeriodName = 'Triassic' THEN 1 END) AS "Triassic",
    COUNT(CASE WHEN p.PeriodName = 'Jurassic' THEN 1 END) AS "Jurassic",
    COUNT(CASE WHEN p.PeriodName = 'Paleocene' THEN 1 END) AS "Paleocene",
    COUNT(CASE WHEN p.PeriodName = 'Miocene' THEN 1 END) AS "Miocene",
    COUNT(CASE WHEN p.PeriodName = 'Pliocene' THEN 1 END) AS "Pliocene",
    COUNT(CASE WHEN p.PeriodName = 'Pleistocene' THEN 1 END) AS "Pleistocene"

FROM Rocks r
JOIN Formations f ON r.FormationID = f.FormationID
JOIN Periods p ON f.PeriodID = p.PeriodID
JOIN CollectionSites cs ON r.SiteID = cs.SiteID
JOIN Roads rd ON cs.RoadID = rd.RoadID
JOIN Regions rg ON rd.RegionID = rg.RegionID

GROUP BY rd.RoadName
ORDER BY rd.RoadID;