DROP VIEW IF EXISTS RockView;

CREATE VIEW RockView AS
SELECT
    r.RockID,
    r.SampleName,
    cs.State,
    rd.RoadName,
    dm.DistanceCategory,
    cs.DistanceValue,
    cs.LocationComments,
    r.MapLocation,
    r.ElevationFt,
    f.FormationName,
    p.PeriodName,
	t.CollectionDate,
	r.Comments

FROM Rocks r

JOIN CollectionSites cs
    ON r.SiteID = cs.SiteID

JOIN Roads rd
    ON cs.RoadID = rd.RoadID

JOIN DistanceMarkers dm
    ON cs.DistanceID = dm.DistanceID

JOIN Formations f
    ON r.FormationID = f.FormationID

JOIN Periods p
    ON f.PeriodID = p.PeriodID

JOIN Trips t
	ON r.TripID = t.TripID;