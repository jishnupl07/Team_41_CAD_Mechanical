import cadquery as cq
s=cq.importers.importStep('Trial41/Trial41.step').solids().vals()
assert len(s)==89 and all(v.isValid() for v in s)
cq.exporters.export(cq.Compound.makeCompound(s),'Trial41/Trial41_Flat.stp',exportType='STEP')
a=cq.importers.importStep('Trial41/Trial41_Flat.stp').solids().vals()
print(len(a),all(v.isValid() for v in a))
