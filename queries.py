from sqlalchemy import func
from models import Album, Artist, Genre, InvoiceLine, Playlist, Track


def question_01_artistes_tries(session):
    return session.query(Artist).order_by(Artist.name.asc()).all()


def question_02_artistes_commencant_par_a(session):
    return session.query(Artist).filter(Artist.name.like("A%")).order_by(Artist.name.asc()).all()


def question_03_top_10_morceaux_longs(session):
    duree_minutes = (Track.milliseconds / 60000.0).label("duree_minutes")
    return (
        session.query(Track.name, duree_minutes)
        .order_by(Track.milliseconds.desc())
        .limit(10)
        .all()
    )


def question_04_morceaux_par_genre(session):
    nb_morceaux = func.count(Track.id).label("nb_morceaux")
    return (
        session.query(Genre.name, nb_morceaux)
        .outerjoin(Track, Genre.id == Track.genre_id)
        .group_by(Genre.id, Genre.name)
        .order_by(nb_morceaux.desc(), Genre.name.asc())
        .all()
    )


def question_05_duree_moyenne_minutes(session):
    moyenne = session.query(func.avg(Track.milliseconds) / 60000.0).scalar()
    return float(moyenne) if moyenne is not None else 0.0


def question_06_albums_queen(session):
    return (
        session.query(Album)
        .join(Artist, Album.artist_id == Artist.id)
        .filter(Artist.name == "Queen")
        .order_by(Album.title.asc())
        .all()
    )


def question_07_top_10_artistes_albums(session):
    nb_albums = func.count(Album.id).label("nb_albums")
    return (
        session.query(Artist.name, nb_albums)
        .join(Album, Artist.id == Album.artist_id)
        .group_by(Artist.id, Artist.name)
        .order_by(nb_albums.desc(), Artist.name.asc())
        .limit(10)
        .all()
    )


def question_08_top_5_albums_longs(session):
    duree_totale_ms = func.sum(Track.milliseconds).label("duree_totale_ms")
    return (
        session.query(
            Album.title,
            Artist.name.label("artiste"),
            duree_totale_ms,
            (func.sum(Track.milliseconds) / 60000.0).label("duree_minutes"),
        )
        .join(Artist, Album.artist_id == Artist.id)
        .join(Track, Album.id == Track.album_id)
        .group_by(Album.id, Album.title, Artist.name)
        .order_by(duree_totale_ms.desc())
        .limit(5)
        .all()
    )


def question_09_total_morceaux_iron_maiden(session):
    total = (
        session.query(func.count(Track.id))
        .join(Album, Track.album_id == Album.id)
        .join(Artist, Album.artist_id == Artist.id)
        .filter(Artist.name == "Iron Maiden")
        .scalar()
    )
    return int(total or 0)


def question_10_morceaux_playlist_brazilian_music(session):
    return (
        session.query(Track)
        .join(Track.playlists)
        .filter(Playlist.name == "Brazilian Music")
        .order_by(Track.name.asc())
        .all()
    )


def question_11_top_5_genres_revenu(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity).label("revenu")
    return (
        session.query(Genre.name, revenu)
        .join(Track, Genre.id == Track.genre_id)
        .join(InvoiceLine, Track.id == InvoiceLine.track_id)
        .group_by(Genre.id, Genre.name)
        .order_by(revenu.desc())
        .limit(5)
        .all()
    )


def question_12_top_5_artistes_revenu(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity).label("revenu")
    return (
        session.query(Artist.name, revenu)
        .join(Album, Artist.id == Album.artist_id)
        .join(Track, Album.id == Track.album_id)
        .join(InvoiceLine, Track.id == InvoiceLine.track_id)
        .group_by(Artist.id, Artist.name)
        .order_by(revenu.desc())
        .limit(5)
        .all()
    )

