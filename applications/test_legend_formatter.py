import unittest

from applications.legend_formatter import convert_html_legend_1


class LegendFormatterTest(unittest.TestCase):

    def test_legacy_edge_colors_follow_the_node_colors(self):
        graph = {'data': {'description': '''
            <table>
                <tr><td><font color="#111111">&#9632;</font>Protein</td></tr>
                <tr><td><font color="#222222">&#9650;</font>Complex</td></tr>
            </table>
            <table>
                <tr><td><font color="#333333">&#10230;</font>Activates</td></tr>
                <tr><td><font color="#444444">&#8867;</font>Inhibits</td></tr>
            </table>
        '''}}

        legend = convert_html_legend_1(graph, {})['legend']

        self.assertEqual(legend['nodes']['Protein']['background-color'], '#111111')
        self.assertEqual(legend['nodes']['Complex']['background-color'], '#222222')
        self.assertEqual(legend['edges']['Activates']['line-color'], '#333333')
        self.assertEqual(legend['edges']['Inhibits']['line-color'], '#444444')
