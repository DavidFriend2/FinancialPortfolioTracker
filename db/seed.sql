-- Populates the portfolio_tracker tables with initial records

-- USER is a keyword in Postgres, so the schema must be explicitly written.
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'JohnDoe', 'johndoe@gmail.com', 'AD56445DF'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'JaneDoe', 'janedoe9@gmail.com', 'AD56445E1'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'PennyCent', 'pc324@gmail.com', 'DD564C5DF'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'FrogLover', 'froglove2@gmail.com', 'CD56AA5DF'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'SparkFan', 'sparks54@gmail.com', 'ED56AA5EF'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'PizzaLover543', 'pizza5454@gmail.com', 'EEAACCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'HotDogLover123', 'hd123@gmail.com', '13AACCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'BlueTiger7465', 'bTigers@gmail.com', '13AADCDD6'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'CloudyLion', 'cloudylion@gmail.com', '33AACCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'SweetStrawberry', 'strawberrysweet@gmail.com', 'A3AACCFD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'BoxySquare', 'LotsOfBoxes@gmail.com', 'DDFACCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'TriangularFish', 'triangularfish@gmail.com', '23AACCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'LovelyTonic', 'lovelytonic@gmail.com', '43AABBED5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'PopcornCheese', 'popcorncheese@gmail.com', '13EC6CDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'GrandEagle', 'ge324@gmail.com', '13AACEFD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'HumbleFalcon', 'humblefalcon3@gmail.com', '53AACCDC5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'NavyLover', 'navylove@gmail.com', 'B33243DC5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'ShipFan', 'shipsahoy@gmail.com', 'E3AACCDD6'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'AgileDeer', 'ad123@gmail.com', 'B3AACCDD7'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'LittleTomato', 'littletomate@gmail.com', 'D3AACCDD8'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'StrawberryShortcake', 'strawberrycakes@gmail.com', '93AAC1DD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'BigCheese', 'cheesefan@gmail.com', '63ABCCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'NePatriot', 'Patriots@gmail.com', '53AACCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'Banshee3', 'banshee@gmail.com', '43AABCDC5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'MatchaTea', 'matchaTea@gmail.com', 'AADACCEF1'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'RamenLover', 'ramenlife@gmail.com', '43AADCDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'RocksAndStones', 'mineralfan@gmail.com', '54AACCDA5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'HardSkeleton', 'hardskeleton@gmail.com', '56AACCBD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'RoughDiamond', 'pinkdiamond@gmail.com', '57AAACDD5'); 
INSERT INTO portfolio_tracker_schema.USER VALUES(DEFAULT, 'ShinyCoal', 'shinycoal143@gmail.com', '59AAECDD5');

-- Populate the Administrators
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JohnHammer', 'johnhammer@gmail.com', 'ABCDEF123'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JaneHammer', 'janehammer@gmail.com', 'DECDEF735'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JasonKeel', 'jasonkeel@gmail.com', 'CBCDEF775'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JeanSmith', 'jeansmith@gmail.com', 'DBCDEF866'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'LeonVandertramp', 'leonvandertramp@gmail.com', 'ACCDEF327'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'BillPlaster', 'billplaster@gmail.com', '121DEF728'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'AlicePlace', 'aliceplace@gmail.com', '111DE4129'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'AndrewSteele', 'andrewsteele@gmail.com', '87CD3F12A'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'BrianValle', 'brianvalle@gmail.com', '434D2F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'PeterPomegranate', 'peterpomegranate@gmail.com', '7BCD1F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'LaurenSmith', 'laurensmith@gmail.com', '6BCD5F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'PeterVidar', 'petervidar@gmail.com', '2BCD7F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'MarieWright', 'mariewright@gmail.com', '4BCD8F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JacobBeauregard', 'jacobbeauregard@gmail.com', '5BCD2F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'GerardFisher', 'gerardfisher@gmail.com', '2BCD6F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'PamWilliams', 'pamwilliams@gmail.com', '1BCD5F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JohnBrown', 'johnbrown@gmail.com', '9BCD5F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JenniferDavis', 'jenniferdavis@gmail.com', '8BCDAF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'ChristopherMiller', 'christophermiller@gmail.com', '7BCDCF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JohnJones', 'johnjones@gmail.com', '6BCD6F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JackSmith', 'jacksmith@gmail.com', '5BCD2F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'WilsonHarris', 'wilsonharris@gmail.com', 'BBCD3F12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'WilliamMartin', 'williammartin@gmail.com', 'DBCDCF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'ChloeFisher', 'chloefisher@gmail.com', 'EBCDAF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'ReneeDupont', 'reneedupont@gmail.com', '4BCDDF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'RudolfYork', 'rudolfyork@gmail.com', 'FBCDFF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'HenryBaker', 'henrybaker@gmail.com', '1BC1CF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JoeTanner', 'joetanner@gmail.com', 'ABC1AF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'JamesMartinez', 'jamesmartinez@gmail.com', 'EBC2AF12B'); 
INSERT INTO portfolio_tracker_schema.ADMINISTRATOR VALUES(DEFAULT, 'EricKleiner', 'erickleiner@gmail.com', 'A3CD4F12B');

-- Populate Investor
-- Takes one USER_ID from USER to randomly populate INVESTOR
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);
		
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);
		
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);
		
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);
		
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);
		
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);
		
INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

INSERT INTO portfolio_tracker_schema.INVESTOR 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.INVESTOR) 
		ORDER BY RANDOM() LIMIT 1), 
		NULL);

-- Populate Site Usage Log
-- Use same method as in INVESTOR to randomly populate SITE_USAGE_LOG.
-- TODO: Add Advisor Logs
INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'PAGE_VISIT', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'SESSION_START', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'PAGE_VISIT', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');
INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'PAGE_VISIT', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'PAGE_VISIT', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');
INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'SESSION_START', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'SESSION_START', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');
INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'SESSION_START', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');
INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'SESSION_START', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');

INSERT INTO portfolio_tracker_schema.SITE_USAGE_LOG 
	VALUES(DEFAULT, DEFAULT, 'LOGIN', 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT USER_ID FROM portfolio_tracker_schema.SITE_USAGE_LOG) 
		ORDER BY RANDOM() LIMIT 1), 
		'INVESTOR');


-- Populate Transaction
-- TODO: Must wait for stocks to be done.

-- Populate Watch List
-- Use the same method as INVESTOR to populate owner_id randomly.
INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST) 
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST) 
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST) 
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

INSERT INTO portfolio_tracker_schema.WATCH_LIST 
	VALUES(DEFAULT, 
		(SELECT USER_ID FROM portfolio_tracker_schema.USER WHERE USER_ID NOT IN 
		(SELECT OWNER_ID FROM portfolio_tracker_schema.WATCH_LIST)
		ORDER BY RANDOM() LIMIT 1), 
		DEFAULT);

-- Populate Watches
-- TODO: Wait for Stock to be populated.