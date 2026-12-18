Astronomers have now confirmed about 6,500 planets around other stars. The first were found in 1992, around a pulsar, and the first around a Sun-like star in 1995; the count passed 1,000 in 2014 and 5,000 in 2022. This dataset lists every confirmed exoplanet, with its discovery year, method and telescope, its size, mass and orbit, its star and its distance, plus the number discovered each year by each method, from the NASA Exoplanet Archive.

## What stands out

- **Most planets are found by the shadows they cast.** Three in four (4,800) were found by the transit method, which spots the dimming as a planet passes in front of its star; another 1,200 by radial velocity, the wobble a planet causes in its star.
- **Kepler found over half of them.** NASA's Kepler telescope and its K2 mission found 3,300 planets; their batches made 2014 (872) and 2016 (1,503) the biggest years. TESS, Kepler's successor, has found 1,000.
- **2026 has been the busiest year since 2021**, with 399 planets so far.
- **The nearest is 4.2 light years away**: two planets around Proxima Centauri, the closest star to the Sun. Half of all known exoplanets are more than 1,100 light years away.

## Data

- `data/discoveries.csv`: planets discovered each year by each method, 1992 to 2026.
- `data/planets.csv`: one row per confirmed planet (6,488 at the time of writing): name, host star, number of stars and planets in its system, discovery year, method and facility, orbital period and distance from its star, radius and mass (in Earth units), equilibrium temperature, its star's type, temperature, radius and mass, distance from the Sun and sky position.

Values come from the archive's composite table, which picks the best available measurement of each property for each planet from the published papers, so a row can mix values from different studies. Many planets have no measured radius or mass: transit gives a radius, radial velocity a minimum mass. The archive adds newly confirmed planets each week and can retract or rename planets.

## Source and licence

[NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), [Planetary Systems Composite Parameters](https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars) table, via its TAP service. The archive states no licence; its data are factual measurements compiled from published papers. It asks to be acknowledged: "This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program." For individual values it also asks that the original paper be cited (the archive lists the reference for each). We label the package CC-BY-4.0 to carry the acknowledgement.

## Upkeep

Updated weekly. A scheduled job (`scripts/build.py`) queries the archive, rebuilds both files and commits them when the data has changed, after a data check.
