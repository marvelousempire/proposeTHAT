from pathlib import Path
import json, unittest, tempfile
import builder as B
class TestBuilder(unittest.TestCase):
    def load(self,key='drape'):return B.load(B.ROOT/'examples'/(key+'.json'))
    def test_families(self):
        self.assertEqual(self.load()['units'],'m')
        self.assertEqual(self.load('resonator')['id'],'resonator')
    def test_foreign_execution(self):
        for key in ['script','file','url']:
            d=self.load();d[key]='source'
            with self.assertRaises(ValueError):B.validate(d)
    def test_invalid(self):
        for key,value in [('shape','house'),('size',[1,0,1]),('at',[1,0,float('nan')]),('rotation',[0,0,721]),('name','../dir'),('role','wind'),('material','missing'),('name','plinth')]:
            d=self.load();d['objects'][0][key]=value
            with self.assertRaises(ValueError):B.validate(d)
    def test_units(self):
        d=self.load();d['units']='ft'
        with self.assertRaises(ValueError):B.validate(d)
    def test_empty_mass(self):
        d=self.load('resonator');d['objects'][4]['mass_kg']=0
        with self.assertRaises(ValueError):B.validate(d)
    def test_held_file(self):
        with tempfile.TemporaryDirectory() as name:
            p=Path(name)/'x.json';p.write_text('{"id":1,"id":2}')
            with self.assertRaisesRegex(ValueError,'Duplicate'):B.load(p)
    def test_rearrange(self):
        d=self.load();d['objects'][1]['at']=[3,3,3];self.assertIs(B.validate(d),d)
    def test_outside(self):
        d=self.load();d['camera']=[0,2,-120]
        with self.assertRaises(ValueError):B.validate(d)
    def test_cone(self):
        d=self.load('lamp');self.assertEqual(len(d['objects']),20)
        next(o for o in d['objects'] if o['shape']=='cone')['top']=10
        with self.assertRaises(ValueError):B.validate(d)
    def test_identifiers(self):
        d=self.load();d['objects'][0]['name']='seconds'
        with self.assertRaises(ValueError):B.validate(d)
