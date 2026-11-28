CREATE DATABASE IF NOT EXISTS symptoms_checker;
USE symptoms_checker;

DROP TABLE IF EXISTS advices;
DROP TABLE IF EXISTS medicines;
DROP TABLE IF EXISTS diseases;
DROP TABLE IF EXISTS symptoms;

CREATE TABLE symptoms (
    ID CHAR(4) PRIMARY KEY,Symptom_Name VARCHAR(120) NOT NULL
);
CREATE TABLE diseases (
    ID CHAR(4) PRIMARY KEY,Disease_Name VARCHAR(120) NOT NULL,Symptom_ID VARCHAR(120)
);
CREATE TABLE medicines (
    ID CHAR(4) PRIMARY KEY,Medicine_Name VARCHAR(120) NOT NULL,Symptom_ID VARCHAR(120),Disease_ID VARCHAR(120)
);
CREATE TABLE advices (
    ID CHAR(4) PRIMARY KEY,consulting_advice VARCHAR(500),Symptom_ID VARCHAR(120)
);

-- Symptoms Table:
Insert into symptoms values('S001','Headache');
Insert into symptoms values('S002','Stomach pain');
Insert into symptoms values('S003','Fast heart rate');
Insert into symptoms values('S004','Pain in muscles');
Insert into symptoms values('S005','Vomiting');
Insert into symptoms values('S006','Loose stools');

Insert into symptoms values('S007','Fatigue');
Insert into symptoms values('S008','Blurred vision');
Insert into symptoms values('S009','Sudden weight loss');
Insert into symptoms values('S010','Sudden weight gain' );
Insert into symptoms values('S011','Difficulty in swallowing');
Insert into symptoms values('S012','Fever');
Insert into symptoms values('S013','Dry cough');
Insert into symptoms values('S014','Indigestion');
Insert into symptoms values('S015','Paralysis');
Insert into symptoms values('S016','Back pain');
Insert into symptoms values('S017','unconsciousness');
Insert into symptoms values('S018','Sneezing');
Insert into symptoms values('S019','Weakness');
Insert into symptoms values('S020','Temporary loss in vision');
Insert into symptoms values('S021','Sudden vision loss');
Insert into symptoms values('S022','Excessive thirst');
Insert into symptoms values('S023','Excessive urination');
Insert into symptoms values('S024','Sore throat');
Insert into symptoms values('S025','Swelling');

Insert into symptoms values('S026','Hair loss');
Insert into symptoms values('S027','Irregular periods');
Insert into symptoms values('S028','Runny nose');
Insert into symptoms values('S029','Sensitivity to light');
Insert into symptoms values('S030','Dust allergy');
Insert into symptoms values('S031','Itching');
Insert into symptoms values('S032','Body ache');
Insert into symptoms values('S033','Shortness of breath');
Insert into symptoms values('S034','Chest pressure');
Insert into symptoms values('S035','Dehydration');
Insert into symptoms values('S036','Pain in liver region');
Insert into symptoms values('S037','Insufficient urination');
Insert into symptoms values('S038','Shivering');
Insert into symptoms values('S039','Cramps');
Insert into symptoms values('S040','Mental confusion');
Insert into symptoms values('S041','Red spots');
Insert into symptoms values('S042','Joint pain');
Insert into symptoms values('S043','Water electrolyte imbalance');
Insert into symptoms values('S044','Blood vomiting');

Insert into symptoms values('S045','Wheezing');
Insert into symptoms values('S046','Swollen lymph nodes');
Insert into symptoms values('S047','Blister');
Insert into symptoms values('S048','Ulcers');
Insert into symptoms values('S049','Swollen blood vessels');
Insert into symptoms values('S050','Oral thrush');
Insert into symptoms values('S051','Bleeding gums');
-- Diseases Table:
Insert into diseases values ('D001','Typhoid','S001,S012,S002,S004,S019,S005,S006');
Insert into diseases values ('D002','Stroke','S008,S020,S021,S015,S001,S011');
Insert into diseases values ('D003','Diabetes','S012,S033,S035,S045,S003,S013');
Insert into diseases values ('D004','Conjunctivitis','S018,S028,S029');
Insert into diseases values ('D005','Gastroenteritis','S039,S006,S005,S014,S007,S035,S012,S003,S001,S009,S019,S037');
Insert into diseases values ('D006','Influenza','S012,S013,S004,S007,S001,S035,S032,S034,S024,S033,S046');


Insert into diseases values ('D007','Malaria','S001,S002,S004,S007,S012,S038,S003,S005,S040');
Insert into diseases values ('D008','Pneumonia','S012,S033,S035,S045,S003,S007,S013');
Insert into diseases values ('D009','Dengue','S001,S004,S005,S007,S016,S041,S042,S012');
Insert into diseases values ('D010','Cholera','S002,S005,S006,S019,S035,S043');
Insert into diseases values ('D011','HIV','S002,S005,S006,S007,S009,S011,S012,S013,S024,S035,S043,S001,S046,S048,S050');
Insert into diseases values ('D012','Aids','S002,S005,S006,S007,S009,S011,S012,S013,S024,S035,S043,S001,S046,S048,S050');
Insert into diseases values ('D013','Liver cirrhosis','S002,S006,S009,S010,S004,S025,S031,S033,S040,S044,S049');
Insert into diseases values ('D014','Tuberculosis','S004,S007,S012,S013,S033,S046');
Insert into diseases values ('D015','Anthrax','S001,S004,S012,S024,S031,S033,S046,S047,S013');
Insert into diseases values ('D016','Poliomyelitis','S001,S004,S007,S012');


Insert into diseases values ('D017','Lyme','S001,S004,S012,S025,S042');
Insert into diseases values ('D018','Mononucleosis','S012,S013,S018,S028');
Insert into diseases values ('D019','Respiratory syncytial virus','S001,S007,S011,S012,S024,S032,S038,S046');
Insert into diseases values ('D020','Anaemia','S001,S003,S007,S019,S033');
Insert into diseases values ('D021','Thyroid','S007,S026 ,S038');
Insert into diseases values ('D022','Goitre','S007,S026,S038');
Insert into diseases values ('D023','Chicken pox','S007,S012,S001,S024,S031,S041,S046,S047,S048');
Insert into diseases values ('D024','Measles','S007,S012,S013,S028,S001,S046,S024,S006,S029,S018');
Insert into diseases values ('D025','Alzheimer','S040');
Insert into diseases values ('D026','Bronchitis','S013,S007,S001,S024,S028,S033,S034');
Insert into diseases values ('D027','Acute myeloid leukemia','S042,S007,S012,S033 ,S041,S046,S009' );
Insert into diseases values ('D028','Chlamydia','S002');
Insert into diseases values ('D029','Filariasis','S032,S038,S049,S046');

Insert into diseases values ('D030','Urinary tract infection','S002,S007,S012,S039');
Insert into diseases values ('D031','Acute cholecystitis' ,'S002,S005,S038,S012');
Insert into diseases values ('D032','Campylobacter infection ','S006,S012,S002,S005,S039');
Insert into diseases values ('D033','Gingivitis','S051');
Insert into diseases values ('D034','Endometriosis','S002,S027,S039,S006');
Insert into diseases values ('D035','Polycystic ovary syndrome ','S027,S010');

-- Medicine Table:
Insert into medicines values('M001','Atorvastatin',NULL,'D002');
Insert into medicines values('M002','Levothyroxine',NULL,'D021,D022');
Insert into medicines values('M003','metformin',NULL,'D003,D035');
Insert into medicines values('M004','Lisinopril',NULL,'D003');
Insert into medicines values('M005','Amlodipine',NULL,'D002');
Insert into medicines values('M006','Metoprolol',NULL,'D002');
Insert into medicines values('M007','Albuterol',NULL,'D026');
Insert into medicines values('M008','Omeprazole','S002,S014','D005');

Insert into medicines values('M009','Losartan',NULL,'D003,D002');
Insert into medicines values('M010','Gabapentin',NULL,'D003');
Insert into medicines values('M011','ciprofloxacin','S018,S028,S030','D001,D015,D032,D010');
Insert into medicines values('M012','Clopidogrel',NULL,'D002');
Insert into medicines values('M013','Dipyridamole',NULL,'D002');
Insert into medicines values('M014','Chloramphenicol',NULL,'D004');
Insert into medicines values('M015','Metoclopramide',NULL,'D003,D005');
Insert into medicines values('M016','Zofran',NULL,'D005');
Insert into medicines values('M017','loperamide','S006','D005');
Insert into medicines values('M018','Paracetamol','S001,S004,S012','D009,D018,D024');
Insert into medicines values('M019','Rapivab',NULL,'D006');
Insert into medicines values('M020','Relenza',NULL,'D006');
Insert into medicines values('M021','Chloroquine',NULL,'D007');
Insert into medicines values('M022','Azithromycin',NULL,'D008,D010,D026,D028');
Insert into medicines values('M023','Crocin','S009','D009');
Insert into medicines values('M024','Dolo 650-mg','S005','D009');


Insert into medicines values('M025','Doxycycline',NULL,'D015,D007,D008,D010,D017,D028,D033');
Insert into medicines values('M026','Dolutegravir',NULL,'D011');
Insert into medicines values('M027','Bictegravir',NULL,'D011');
Insert into medicines values('M028','Antiretroviral therapy',NULL,'D012');
Insert into medicines values('M029','Ursodiol',NULL,'D013');
Insert into medicines values('M030','Rifampin',NULL,'D014');
Insert into medicines values('M031','Isoniazid',NULL,'D014');
Insert into medicines values('M032','Pyrazinamide',NULL,'D014');
Insert into medicines values('M033','Ethambutol',NULL,'D014');
Insert into medicines values('M034','Palibizumab',NULL,'D019');
Insert into medicines values('M035','Vitamin b12','S007','D020');
Insert into medicines values ('M036','Ibuprofen','S025,S038,S042','D018,D024');
Insert into medicines values('M037','Galantamine',NULL,'D025');
Insert into medicines values('M038','Rivastigmine',NULL,'D025');
Insert into medicines values('M039','Donepezil',NULL,'D025');
Insert into medicines values('M040','Acyclovir',NULL,'D023');
Insert into medicines values('M041','Idamycin',NULL,'D027');


Insert into medicines values('M042','Diethylcarbamazine citrate',NULL,'D029');
Insert into medicines values('M043','Nitrofurantoin',NULL,'D030');
Insert into medicines values('M044' ,'Trimethoprim-sulfamethoxazole',NULL,'D030');
Insert into medicines values('M045','Fosfomycin',NULL,'D030');
Insert into medicines values('M046','Ampicillin',NULL,'D031');
Insert into medicines values('M047','Piperacillin',NULL,'D031');
Insert into medicines values('M048','Tetracycline hydrochloride',NULL,'D033');
Insert into medicines values('M049','Minocycline',NULL,'D033');
Insert into medicines values('M050','Inactivated polio  vaccine',NULL,'D034,D016');
Insert into medicines values('M051','Metronidazol','S034',NULL);
Insert into medicines values('M052','Letrozole',NULL,'D035');
Insert into medicines values('M053','Clomiphene',NULL,'D035');
Insert into medicines values('M054','Voveran','S004,S016','D053');
Insert into medicines values('M055','Trocare-P','S008','D054');
Insert into medicines values('M056','Capcof-DX','S013','D055');
Insert into medicines values('M057','Isotine eye drop','S021','D056');


Insert into medicines values('M058','Desmopressin lyophilisate','S022','D057');
Insert into medicines values('M059','Calamine','S031','D058');
Insert into medicines values('M060','Ezorb forte','S039','D059');
Insert into medicines values('M061','Bronchodilators','S045','D060');
Insert into medicines values('M062','Corticosteroid cream','S047','D061');
Insert into medicines values('M063','Beat HF-5','S003','D062');
Insert into medicines values('M064','Ditropan','S023','D063');
Insert into medicines values('M065','Acetaminophen','S036',null);

-- Advice Table:
Insert into advices values('A001','Walking regularly; eat only protein food; avoid junk foods','S010');
Insert into advices values('A002','Try to eat smaller and more frequent meals','S011');
Insert into advices values('A003','No smoking during that time period','S020');
Insert into advices values('A004','Saline gargling','S024');
Insert into advices values('A005','Eat nutritious food','S017,S026');
Insert into advices values('A006','Wear opticals','S029');

Insert into advices values('A007','Take good rest','S032');
Insert into advices values('A008','Use a propped-up position','S033');
Insert into advices values('A009','Maintain personal hygiene','S050');
Insert into advices values('A010','Give physiotherapy','S015,S019');
Insert into advices values('A011','Seek medical advice','S027,S034,S040,S041,S044,S046,S048,S049');
Insert into advices values('A012','Eat fluid items','S035,S037');
Insert into advices values('A013','Drink more water','S043');






