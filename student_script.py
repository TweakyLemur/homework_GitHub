import ROOT

hist = ROOT.TH1F("hist", "Example Histogram", 100, 0, 10)

for i in range(2000):
    hist.Fill(ROOT.gRandom.Gaus(5, 1))

print("Number of entries:", hist.GetEntries())
