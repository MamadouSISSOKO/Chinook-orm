from import_csv import importer_csvs
from models import SessionLocal
import queries as q


def main():
    importer_csvs()
    with SessionLocal() as session:
        print("1. Artistes (5 premiers) :", [a.name for a in q.question_01_artistes_tries(session)[:5]])
        print("2. Artistes en 'A' :", [a.name for a in q.question_02_artistes_commencant_par_a(session)])
        print("3. Top 10 morceaux longs :", [(nom, round(mins, 2)) for nom, mins in q.question_03_top_10_morceaux_longs(session)])
        print("4. Morceaux par genre :", q.question_04_morceaux_par_genre(session))
        print("5. Duree moyenne (min) :", round(q.question_05_duree_moyenne_minutes(session), 2))
        print("6. Albums de Queen :", [al.title for al in q.question_06_albums_queen(session)])
        print("7. Top 10 artistes (albums) :", q.question_07_top_10_artistes_albums(session))
        print("8. Top 5 albums longs :", [(t, art, round(m, 2)) for t, art, _, m in q.question_08_top_5_albums_longs(session)])
        print("9. Total morceaux Iron Maiden :", q.question_09_total_morceaux_iron_maiden(session))
        print("10. Playlist Brazilian Music :", [tr.name for tr in q.question_10_morceaux_playlist_brazilian_music(session)])
        print("11. Top 5 genres (revenu) :", [(g, round(r, 2)) for g, r in q.question_11_top_5_genres_revenu(session)])
        print("12. Top 5 artistes (revenu) :", [(a, round(r, 2)) for a, r in q.question_12_top_5_artistes_revenu(session)])


if __name__ == "__main__":
    main()
