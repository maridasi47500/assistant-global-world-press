CREATE TABLE  IF NOT EXISTS contacts (
	contact_id INTEGER PRIMARY KEY,
	first_name TEXT NOT NULL,
	last_name TEXT NOT NULL,
	email TEXT NOT NULL UNIQUE,
	phone TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS groups (
   group_id INTEGER PRIMARY KEY,
   name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS contact_groups(
   contact_id INTEGER,
   group_id INTEGER,
   PRIMARY KEY (contact_id, group_id),
   FOREIGN KEY (contact_id) 
      REFERENCES contacts (contact_id) 
         ON DELETE CASCADE 
         ON UPDATE NO ACTION,
   FOREIGN KEY (group_id) 
      REFERENCES groups (group_id) 
         ON DELETE CASCADE 
         ON UPDATE NO ACTION
);
INSERT OR IGNORE INTO contacts (contact_id, first_name, last_name, email, phone)
VALUES( '1', 'anonyme', 'noname', 'anonymous@email.fr', '+2653546434');
INSERT OR IGNORE INTO contacts (contact_id, first_name, last_name, email, phone)
VALUES( '2', 'anne onim', 'onim', 'anne.onim@email.com', '+86877779898');
create table if not exists country(
        id integer primary key autoincrement,
        name text
                    );
create table if not exists city(
        id integer primary key autoincrement,
        name text
                    );
create table if not exists location(
        id integer primary key autoincrement,
        name text,
            lat text,
            lon text,
            city_id text,
            country_id text
                    );
create table if not exists language(
        id integer primary key autoincrement,
        name text,
        short_name text
                    );
create table if not exists mycontact(
        id integer primary key autoincrement,
        keywords text,
            name text,
            phone text,
            country_id text,
            location_id text,
            email text,
            language_id text,
            username text,
            password text
                    );
create table if not exists message(
        id integer primary key autoincrement,
        mycontact1_id text,
            mycontact2_id text,
            content text
                    );
create table if not exists post(
        id integer primary key autoincrement,
        mycontact_id text,
            title text,
            content text
                    );
create table if not exists comment(
        id integer primary key autoincrement,
        post_id text,
            mycontact_id text,
            content text
                    );
create table if not exists news(
        id integer primary key autoincrement,
        title text,
            url text,
            created_at text
                    );
