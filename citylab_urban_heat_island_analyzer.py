# cell: (name, albedo 0-1, vegetation 0-1, building density 0-1, traffic 0-1)
CELLS = [("Old Bazaar", .18, .05, .95, .9), ("CBD Towers", .25, .10, .90, .85),
         ("Rail Yard", .15, .02, .60, .70), ("Suburb East", .30, .45, .45, .40),
         ("University", .28, .55, .40, .35), ("Riverfront", .35, .65, .25, .30),
         ("Industrial", .16, .08, .70, .80), ("Garden Colony", .32, .70, .30, .25),
         ("Airport Apron", .22, .03, .35, .60), ("Hill Park", .30, .90, .05, .10)]
RURAL_C = 34.0

def surface_temp(cell, extra_veg=0.0, extra_albedo=0.0):
    _, albedo, veg, density, traffic = cell
    veg = min(1.0, veg + extra_veg); albedo = min(0.85, albedo + extra_albedo)
    return (RURAL_C + 9.0 * (1 - albedo) + 5.5 * density + 2.5 * traffic
            - 7.0 * veg)

def main():
    rows = sorted(((surface_temp(c), c) for c in CELLS), reverse=True)
    print(f"Rural baseline: {RURAL_C:.1f} C\n{'Neighbourhood':<16}{'Temp':>7}{'UHI +':>7}  Class")
    for temp, cell in rows:
        uhi = temp - RURAL_C
        cls = "Severe" if uhi > 8 else "High" if uhi > 5 else "Moderate" if uhi > 2 else "Mild"
        print(f"{cell[0]:<16}{temp:>6.1f}C{uhi:>+6.1f}C  {cls}")
    avg = sum(t for t, _ in rows) / len(rows)
    print(f"\nCity mean: {avg:.1f} C | Heat-island intensity (hottest-rural): {rows[0][0]-RURAL_C:.1f} C")
    print("\nIntervention scenario: +20% tree canopy and cool roofs (albedo +0.25) in top 4 hotspots")
    total_gain = 0.0
    for temp, cell in rows[:4]:
        new = surface_temp(cell, extra_veg=0.20, extra_albedo=0.25)
        total_gain += temp - new
        print(f"  {cell[0]:<16} {temp:.1f}C -> {new:.1f}C  (-{temp-new:.1f}C)")
    print(f"Average cooling in treated hotspots: {total_gain/4:.1f} C")

if __name__ == "__main__":
    main()
