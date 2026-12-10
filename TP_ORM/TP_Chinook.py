
from sqlalchemy import (create_engine, Column, Integer,String, ForeignKey, Float, select, func)
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()
mot_de_passe = "admin"
engine = create_engine(f"mysql+pymysql://root:{mot_de_passe}@localhost:3306/chinookdb")


class Artist(Base):
    __tablename__ = "artists"
    artist_id = Column(Integer, primary_key=True)
    name = Column(String)


class Album(Base):
    __tablename__ = "albums"
    album_id = Column(Integer, primary_key=True)
    title = Column(String)
    artist_id = Column(Integer, ForeignKey("artists.artist_id"))


class Genre(Base):
    __tablename__ = "genres"
    genre_id = Column(Integer, primary_key=True)
    name = Column(String)


class Track(Base):
    __tablename__ = "tracks"
    track_id = Column(Integer, primary_key=True)
    name = Column(String)
    album_id = Column(Integer, ForeignKey("albums.album_id"))
    genre_id = Column(Integer, ForeignKey("genres.genre_id"))
    composer = Column(String)
    milliseconds = Column(Integer)
    unit_price = Column(Float)


class Playlist(Base):
    __tablename__ = "playlists"
    playlist_id = Column(Integer, primary_key=True)
    name = Column(String)


class PlaylistTrack(Base):
    __tablename__ = "playlist_track"
    playlist_id = Column(
        Integer, ForeignKey("playlists.playlist_id"),
        primary_key=True
    )
    track_id = Column(
        Integer, ForeignKey("tracks.track_id"),
        primary_key=True
    )


class InvoiceLine(Base):
    __tablename__ = "invoice_line"
    invoice_line_id = Column(Integer, primary_key=True)
    invoice_id = Column(Integer)
    track_id = Column(Integer, ForeignKey("tracks.track_id"))
    unit_price = Column(Float)
    quantity = Column(Integer)

Session = sessionmaker(bind=engine)
session = Session()

# - - - #

#1. Obtenir la liste de tous les artistes, par ordre alphabétique.
def question1():
    result = session.execute(
        select(Artist).order_by(Artist.name.asc())
    )

    return result.scalars().all()


# 2. Obtenir les artistes dont le nom commence par « A ».
def question2():
    result = session.execute(
        select(Artist).where(Artist.name.like("A%"))
    )

    return result.scalars().all()


#3. Obtenir les 10 morceaux les plus longs, avec leur nom et leur durée en minutes.
def question3():
    result = session.execute(
        select(
            Track.name,
            (Track.milliseconds / 60000).label("duree_minutes")
        )
        .order_by(Track.milliseconds.desc())
        .limit(10)
    )

    return result.all()


#4. Obtenir le nombre de morceaux pour chaque genre, en triant du genre le plus fourni au moins fourni.

def question4():
    result = session.execute(
        select(
            Genre.name, func.count(Track.track_id).label("nbr_morceaux")
        )
        .join(Track, Genre.genre_id == Track.genre_id)
        .group_by(Genre.name)
        .order_by(func.count(Track.track_id).desc())
    )

    return result.all()


#5. Obtenir la durée moyenne d'un morceau, en minutes.
def question5():
    result = session.execute(
        select(
            func.avg(Track.milliseconds) / 6000
        )
    )

    return result.scalar()


# 6. Obtenir tous les albums de l'artiste « Queen ».
def question6():
    result = session.execute(
        select(Album.title)
        .join(Artist, Album.artist_id == Artist.artist_id)
        .where(Artist.name == "Queen")
    )

    return result.scalars().all()

# 7. Obtenir les 10 artistes qui ont le plus d'albums, avec ce nombre.
def question7():
    result = session.execute(
        select(
            Artist.name,
            func.count(Album.album_id).label("nbr_albums")
        )
        .join(Album, Artist.artist_id == Album.artist_id)
        .group_by(Artist.artist_id, Artist.name)
        .order_by(func.count(Album.album_id).desc())
        .limit(10)
    )

    return result.all()


#8. Obtenir les 5 albums les plus longs, c'est-à-dire ceux dont la somme des durées des morceaux est la plus grande.
def question8():
    result = session.execute(
        select(
            Album.title,
            func.sum(Track.milliseconds).label("duree_totale")
        )
        .join(Track, Album.album_id == Track.album_id)
        .group_by(Album.album_id, Album.title)
        .order_by(func.sum(Track.milliseconds).desc())
        .limit(5)
    )

    return result.all()


# 9. Obtenir le nombre total de morceaux de l'artiste « Iron Maiden », tous albums confondus.
def question9():
    result = session.execute(
        select(func.count(Track.track_id))
        .join(Album, Track.album_id == Album.album_id)
        .join(Artist, Album.artist_id == Artist.artist_id)
        .where(Artist.name == "Iron Maiden")
    )

    return result.scalar()

#10. Obtenir la liste des morceaux de la playlist « Brazilian Music ».
def question10():
    result = session.execute(
        select(Track.name)
        .join(
            PlaylistTrack,
            Track.track_id == PlaylistTrack.track_id
        )
        .join(
            Playlist,
            PlaylistTrack.playlist_id == Playlist.playlist_id
        )
        .where(Playlist.name == "Brazilian Music")
    )

    return result.scalars().all()

#11. Obtenir les 5 genres qui rapportent le plus, le revenu d'une ligne de facture étant le prix unitaire multiplié par la quantité.
def question11():
    result = session.execute(
        select(
            Genre.name,
            func.sum(
                InvoiceLine.unit_price * InvoiceLine.quantity
            ).label("revenu")
        )
        .join(Track, Genre.genre_id == Track.genre_id)
        .join(
            InvoiceLine,
            Track.track_id == InvoiceLine.track_id
        )
        .group_by(Genre.genre_id, Genre.name)
        .order_by(
            func.sum(
                InvoiceLine.unit_price * InvoiceLine.quantity
            ).desc()
        )
        .limit(5)
    )

    return result.all()

# 12. Obtenir les 5 artistes qui rapportent le plus.
def question12():
    result = session.execute(
        select(
            Artist.name,
            func.sum(
                InvoiceLine.unit_price * InvoiceLine.quantity
            ).label("revenu")
        )
        .join(Album, Artist.artist_id == Album.artist_id)
        .join(Track, Album.album_id == Track.album_id)
        .join(
            InvoiceLine,
            Track.track_id == InvoiceLine.track_id
        )
        .group_by(Artist.artist_id, Artist.name)
        .order_by(
            func.sum(
                InvoiceLine.unit_price * InvoiceLine.quantity
            ).desc()
        )
        .limit(5)
    )

    return result.all()
