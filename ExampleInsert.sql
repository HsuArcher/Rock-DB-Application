
/* General Insert: IDs will automatically increment (only RockID is custom made by the User)
INSERT INTO tableName ( variableName )
Values( value1, value2, value3)
*/

/* CollectionSite query 
SELECT * FROM CollectionSites
WHERE 
	RoadID = (SELECT RoadID FROM Roads WHERE RoadName = 'RoadName')
    AND DistanceID = (SELECT DistanceID FROM DistanceMarkers WHERE DistanceCategory = 'DistanceCategory')	
	AND DistanceValue = 'DistanceValue';
*/

/* Entering a New CollectionSite
INSERT INTO CollectionSites
(
    RoadID,
    DistanceID,
    DistanceValue,
    LocationName
)
VALUES
(
    (SELECT RoadID
     FROM Roads
     WHERE RoadName = 'RoadName'),

    (SELECT DistanceID
     FROM DistanceMarkers
     WHERE DistanceCategory = 'DistanceCategory'),

    'distanceValue',

    'LocationDescription'
);
*/

/* Entering a New Rock Entry (use a query to check if CollectionSite exists)
INSERT INTO Rocks
	(
		RockID,
		SiteID,
		FormationID,
		PeriodID,
		Latitude,
		Longitude,
		ElevationFt,
		CollectionDate,
		Comments
	)
VALUES
	(
		'24-20A',

		(
			SELECT SiteID
			FROM CollectionSites
			WHERE RoadID = 
			(
				SELECT RoadID
				FROM Roads
				WHERE RoadName = 'US60'
			)
			AND DistanceID = 
			(
				SELECT DistanceID
				FROM DistanceMarkers
				WHERE DistanceType = 'Milepost'
			)
			AND MarkerValue = '11'
			AND LocationName = 'Seven Springs'
		),

		(
			SELECT FormationID
			FROM Formations
			WHERE FormationName = 'Cramm Mountain Formation'
		),

		(
			SELECT PeriodID
			FROM Periods
			WHERE PeriodName = 'Early Proterozoic'
		),

		33.944444,
		-111.861800,
		3501,
		'2024-08-06',
		'Example'
	);
*/