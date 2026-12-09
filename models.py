from sqlalchemy import Column, Float, ForeignKey, Integer, String, Table, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DATABASE_URL = "sqlite:///musique.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

playlist_track = Table(
    "playlist_track",
    Base.metadata,
    Column("playlist_id", Integer, ForeignKey("playlist.playlist_id"), primary_key=True),
    Column("track_id", Integer, ForeignKey("track.track_id"), primary_key=True),
)


class Artist(Base):
    __tablename__ = "artist"
    id = Column("artist_id", Integer, primary_key=True)
    name = Column("name", String, nullable=False)
    albums = relationship("Album", back_populates="artist")


class Album(Base):
    __tablename__ = "album"
    id = Column("album_id", Integer, primary_key=True)
    title = Column("title", String, nullable=False)
    artist_id = Column("artist_id", Integer, ForeignKey("artist.artist_id"), nullable=False)
    artist = relationship("Artist", back_populates="albums")
    tracks = relationship("Track", back_populates="album")


class Genre(Base):
    __tablename__ = "genre"
    id = Column("genre_id", Integer, primary_key=True)
    name = Column("name", String, nullable=False)
    tracks = relationship("Track", back_populates="genre")


class Track(Base):
    __tablename__ = "track"
    id = Column("track_id", Integer, primary_key=True)
    name = Column("name", String, nullable=False)
    album_id = Column("album_id", Integer, ForeignKey("album.album_id"))
    genre_id = Column("genre_id", Integer, ForeignKey("genre.genre_id"))
    milliseconds = Column("milliseconds", Integer, nullable=False)
    unit_price = Column("unit_price", Float, nullable=False)

    album = relationship("Album", back_populates="tracks")
    genre = relationship("Genre", back_populates="tracks")
    playlists = relationship("Playlist", secondary=playlist_track, back_populates="tracks")
    invoice_lines = relationship("InvoiceLine", back_populates="track")


class Playlist(Base):
    __tablename__ = "playlist"
    id = Column("playlist_id", Integer, primary_key=True)
    name = Column("name", String, nullable=False)
    tracks = relationship("Track", secondary=playlist_track, back_populates="playlists")


class InvoiceLine(Base):
    __tablename__ = "invoice_line"
    id = Column("invoice_line_id", Integer, primary_key=True)
    track_id = Column("track_id", Integer, ForeignKey("track.track_id"), nullable=False)
    unit_price = Column("unit_price", Float, nullable=False)
    quantity = Column("quantity", Integer, nullable=False)
    track = relationship("Track", back_populates="invoice_lines")


def init_db():
    Base.metadata.create_all(bind=engine)