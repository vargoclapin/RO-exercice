from collections import defaultdict
from .models import Assignment, Caregiver, Visit
from .parser import load_visits 


def group_visits_neighborhood(visits: list[Visit], listed = False) -> list[Visit]:
    """On trie les visites par quartier pour optimiser le time_travel.
    """
    groups: dict[str, list[Visit]] = defaultdict(list)
    for visit in visits:
        groups[visit.neighborhood].append(visit)

    sorted_neighborhoods = sorted(groups.keys(), key=lambda n: len(groups[n]), reverse=True)

    
    result: list[Visit] = []
    for n in sorted_neighborhoods:
        result.extend(groups[n])

    return result

#pour verifier le code
#neighborhood = group_visits_neighborhood(visits = load_visits(), listed = False)
#print(neighborhood)


def group_visits_customer(visits: list[Visit], listed = False) -> list[Visit]:
    """On trie les visites par personne pour optimiser la continuité.
    """
    groups: dict[str, list[Visit]] = defaultdict(list)
    for visit in visits:
        groups[visit.customer].append(visit)

    sorted_customer = sorted(groups.keys(), key=lambda n: len(groups[n]), reverse=True)

    
    result: list[Visit] = []
    for n in sorted_customer:
        if listed:
            result.append(groups[n])
        else:
            result.extend(groups[n])

    return result

#customers = group_visits_customer(visits = load_visits(), listed = True)
#print(customers)

def group_visits_duration(visits: list[Visit], listed = False) -> list[Visit]:
    """On trie les visites par durée pour s'affranchir de la partie du code de solver qui
     comparait les durées de disponibilité des caregivers.
    """

    sorted_customer = sorted(visits, key=lambda n: (n.end - n.start).total_seconds(), reverse=True)


    return sorted_customer

#duration = group_visits_duration(visits = load_visits(), listed = False)
#print(duration==neighborhood)