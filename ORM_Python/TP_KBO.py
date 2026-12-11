import csv
import pandas
from sqlalchemy import create_engine, String, ForeignKey, Index, select, func, text, and_, not_, exists
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship
from datetime import datetime, timedelta

#Echantillonnage STRATIFIE sur la table enterprise

mot_de_passe = "Sixela441_"
engine = create_engine(f"mysql+pymysql://root:{mot_de_passe}@localhost:3306/kbodb")

# on garde 10 % par région
enterprise = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/enterprise.csv", dtype=str)
ech_enterprise = (enterprise.groupby("JuridicalForm", group_keys=False).sample(frac=0.1, random_state=42))

ech_enterprise.to_sql("enterprise", con=engine, if_exists="replace", index=False)
ids_enterprises_retenues = set(ech_enterprise["EnterpriseNumber"])

# échantiollonnage pour etablishment.csv
etab = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/establishment.csv", dtype=str)
ech_etab = etab[etab["EnterpriseNumber"].isin(ids_enterprises_retenues)]
ech_etab.to_sql("etablishment", con=engine, if_exists="replace", index=False)

# idem branch
branch = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/branch.csv", dtype=str)
ech_branch = branch[branch["EnterpriseNumber"].isin(ids_enterprises_retenues)]
ech_branch.to_sql("branch", con=engine, if_exists="replace", index=False)

# ech. identique pour les 4 autres tables via les ID retenu
ids_entites_retenues = ids_enterprises_retenues.union(set(ech_etab["EstablishmentNumber"]))

# Table address
address = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/address.csv", dtype=str)
ech_address = address[address["EntityNumber"].isin(ids_entites_retenues)]
ech_address.to_sql("address", con=engine, if_exists="replace", index=False)


#Table denomination
denomination = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/denomination.csv", dtype=str)
ech_denomination = denomination[denomination["EntityNumber"].isin(ids_entites_retenues)]
ech_denomination.to_sql("denomination", con=engine, if_exists="replace", index=False)

#Table contact
contact = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/contact.csv", dtype=str)
ech_contact = contact[contact["EntityNumber"].isin(ids_entites_retenues)]
ech_contact.to_sql("contact", con=engine, if_exists="replace", index=False)

#Table activity
activity = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/activity.csv", dtype=str)
ech_activity = activity[activity["EntityNumber"].isin(ids_entites_retenues)]
ech_activity.to_sql("activity", con=engine, if_exists="replace", index=False)

# On échantillonne la table des codes en ne gardant que les codes en FR
# Il semble tjr y avoir une ligne FR pour chaques code
code = pandas.read_csv("KboOpenData_0568_2026_12_08_Full/code.csv", dtype=str)
code_fr = code[code["Language"] == "FR"]
code_fr.to_sql("code", con=engine, if_exists="replace", index=False)

pandas.read_csv("KboOpenData_0568_2026_12_08_Full/meta.csv", dtype=str).to_sql("meta", con=engine, if_exists="replace", index=False)

### Declaration des ORM ###

class Base(DeclarativeBase):
    pass

# ORM entreprise
class Enterprise(Base):
    __tablename__ = "enterprise"
    EnterpriseNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    Status: Mapped[str | None] = mapped_column(String(10))
    JuridicalSituation: Mapped[str | None] = mapped_column(String(10))
    TypeOfEnterprise: Mapped[str | None] = mapped_column(String(10))
    JuridicalForm: Mapped[str | None] = mapped_column(String(10))
    JuridicalFormCAC: Mapped[str | None] = mapped_column(String(10))
    StartDate: Mapped[str | None] = mapped_column(String(20))

# ORM Adresse
class Address(Base):
    __tablename__ = "address"
    EntityNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    TypeOfAddress: Mapped[str] = mapped_column(String(10), primary_key=True)
    #CountryNL: Mapped[str | None] = mapped_column(String(100))
    CountryFR: Mapped[str | None] = mapped_column(String(10))
    Zipcode: Mapped[str | None] = mapped_column(String(20))
    MunicipalityFR: Mapped[str | None] = mapped_column(String(200))
    #MunicipalityNL: Mapped[str | None] = mapped_column(String(200))
    StreetFR: Mapped[str | None] = mapped_column(String(200))
    HouseNumber: Mapped[str | None] = mapped_column(String(20))

class Denomination(Base):
    __tablename__ = "denomination"
    EntityNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    Language: Mapped[str] = mapped_column(String(2), primary_key=True)
    TypeOfDenomination: Mapped[str] = mapped_column(String(10), primary_key=True)
    Denomination: Mapped[str | None] = mapped_column(String(200))

class Contact(Base):
    __tablename__ = "contact"
    EntityNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    EntityContact: Mapped[str] = mapped_column(String(10), primary_key=True)
    ContactType: Mapped[str] = mapped_column(String(10), primary_key=True)
    Value: Mapped[str] = mapped_column(String(100), primary_key=True)

class Activity(Base):
    __tablename__ = "activity"
    EntityNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    ActivityGroup: Mapped[str] = mapped_column(String(10), primary_key=True)
    NaceVersion: Mapped[str] = mapped_column(String(10), primary_key=True)
    NaceCode: Mapped[str] = mapped_column(String(20), primary_key=True)
    Classification: Mapped[str] = mapped_column(String(10), primary_key=True)

class Code(Base):
    __tablename__ = "code"
    Category: Mapped[str] = mapped_column(String(50), primary_key=True)
    Code: Mapped[str] = mapped_column(String(20), primary_key=True)
    Language: Mapped[str] = mapped_column(String(5), primary_key=True)
    Description: Mapped[str | None] = mapped_column(String(255))

class Establishment(Base):
    __tablename__ = "establishment"
    EstablishmentNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    StartDate: Mapped[str | None] = mapped_column(String(20))
    EnterpriseNumber: Mapped[str | None] = mapped_column(String(20))

## Questions

# 1. Obtenir les entreprises dont le siège social (adresse de type « REGO ») se trouve dans la commune de « Bruxelles », avec leur dénomination officielle en français.
def question_1(session: Session):
    stmt = (
        select(Enterprise.EnterpriseNumber, Denomination.Denomination)
        .join(Address, Enterprise.EnterpriseNumber == Address.EntityNumber)
        .join(Denomination, Enterprise.EnterpriseNumber == Denomination.EntityNumber)
        .where(
            Address.TypeOfAddress == "REGO",
            Address.MunicipalityFR == "Bruxelles",
            Denomination.Language == "2",
            Denomination.TypeOfDenomination == "001"
        )
    )
    return session.execute(stmt).all()


# 2. Obtenir les entreprises actives (statut « AC ») établies il y a plus de 100 ans et qui n'ont aucun numéro de téléphone.
def question_2(session: Session):
    il_y_a_100_ans = datetime.now() - timedelta(days=365.25 * 100)

    has_phone = exists().where(
        and_(
            Contact.EntityNumber == Enterprise.EnterpriseNumber,
            Contact.ContactType == "TEL"
        )
    )

    stmt = (
        select(Enterprise.EnterpriseNumber, Enterprise.StartDate)
        .where(
            Enterprise.Status == "AC",
            func.str_to_date(Enterprise.StartDate, "%d-%m-%Y") <= il_y_a_100_ans.date(),
            not_(has_phone)
        )
    )
    return session.execute(stmt).all()


# 3. Obtenir les 10 entreprises ayant le plus grand nombre d'établissements.
def question_3(session: Session):
    nb_etab = func.count(Establishment.EstablishmentNumber).label("total_etablissements")
    stmt = (
        select(Enterprise.EnterpriseNumber, nb_etab)
        .join(Establishment, Enterprise.EnterpriseNumber == Establishment.EnterpriseNumber)
        .group_by(Enterprise.EnterpriseNumber)
        .order_by(nb_etab.desc())
        .limit(10)
    )
    return session.execute(stmt).all()


#4. Obtenir, pour chaque forme juridique (en toutes lettres et en français), le nombre d'entreprises actives, de la plus fréquente à la moins fréquente.
def question_4(session: Session):
    nb_ent = func.count(Enterprise.EnterpriseNumber).label("nombre_entreprises")
    stmt = (
        select(Code.Description, nb_ent)
        .join(Code, Enterprise.JuridicalForm == Code.Code)
        .where(
            Enterprise.Status == "AC",
            Code.Category == "JuridicalForm",
            Code.Language == "FR"
        )
        .group_by(Code.Description)
        .order_by(nb_ent.desc())
    )
    return session.execute(stmt).all()


#5. Obtenir les entreprises dont l'activité principale (classification « MAIN », nomenclature NACE 2025) est « Restauration à service complet ». Retrouvez d'abord, dans la table `code`, le code exact de cette activité.
def question_5(session: Session):
    stmt_code = select(Code.Code).where(
        Code.Category == "Nace2025",
        Code.Language == "FR",
        Code.Description.ilike("%Restauration à service complet%")
    )
    nace_code = session.execute(stmt_code).scalar()
    print(f"Code NACE 2025 trouvé : {nace_code}")

    if not nace_code:
        return []

    stmt_ent = (
        select(Enterprise.EnterpriseNumber)
        .join(Activity, Enterprise.EnterpriseNumber == Activity.EntityNumber)
        .where(
            Activity.Classification == "MAIN",
            Activity.NaceVersion == "2025",
            Activity.NaceCode == nace_code
        )
    )
    return session.execute(stmt_ent).all()
