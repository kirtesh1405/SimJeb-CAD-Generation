import unittest
from app import app
from callbacks import PARTS, details, scatter
from pathlib import Path

class ExplorerTests(unittest.TestCase):
    def test_routes(self):
        c = app.server.test_client()
        for url in ["/", "/_dash-layout", "/_dash-dependencies", "/assets/style.css"]:
            with c.get(url) as response: self.assertEqual(response.status_code, 200)
        self.assertNotIn("explorer.js", c.get("/").text)
        def submit(index, values):
            output = list(app.callback_map)[index]
            callback = app.callback_map[output]
            fields = callback["output"]
            outs = [v.to_dict() for v in fields] if isinstance(fields, list) else fields.to_dict()
            inputs = [dict(field, value=value) for field,value in zip(callback["inputs"], values)]
            response = c.post("/_dash-update-component",json=dict(
                output=output, outputs=outs, inputs=inputs, state=[],
                changedPropIds=[inputs[0]["id"]+"."+inputs[0]["property"]]))
            self.assertEqual(response.status_code, 200)
            return response.get_json()["response"]
        chosen = submit(0, [{"points":[{"customdata":"OBJ_0"}]}])["part"]["value"]
        self.assertEqual(chosen, "OBJ_0")
        chart = submit(1, [["Original","V2"],"all","source","501",chosen])
        self.assertIn("501 visible",chart["count"]["children"])

        for key in ['V3_arch_001','V3_other_200','V2_flat_08','SJ_block_12','OBJ_0']:
            result=submit(2,[key,'1821'])
            with c.get(result['preview']['src']) as img:
                self.assertEqual(img.status_code,200)
            result=submit(3,[key,'top'])
            self.assertEqual(result['model']['figure']['data'][0]['type'],'mesh3d')
        for kind in ('step','mesh','plan','sketch'):
            with c.get('/part/V3_arch_001/'+kind) as resp:
                self.assertEqual(resp.status_code,200)
        self.assertEqual(c.get('/part/bad/plan').status_code,404)

    def test_data(self):
        from viewer import VIEWS,source_path,sketch_path,asset
        from callbacks import draw_model
        self.assertEqual(len(PARTS),1821)
        for r in PARTS.values():
            self.assertTrue(source_path(r).exists())
            if r['source']=='V3':
                for key in ('sketch','step','plan'):
                    self.assertTrue(asset(r,key).is_file())
        for view in VIEWS:
            self.assertEqual(draw_model('V3_block_026',view).data[0].type,'mesh3d')
        for family in ('arch','beam','block','butterfly','flat','other'):
            for fit in ('381','501','621','1581','1821'):
                fig,count,_=scatter(['V3'],family,'category',fit,'V3_arch_001')
                self.assertIn('200 visible',count)
        self.assertIn('0 visible',scatter([],'all','source','381','OBJ_0')[1])

if __name__=='__main__':unittest.main()
