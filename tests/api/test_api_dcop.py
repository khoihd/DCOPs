# BSD-3-Clause License
#
# Copyright 2017 Orange
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice,
#    this list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its contributors
#    may be used to endorse or promote products derived from this software
#    without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.


from pydcop.dcop.dcop import DCOP
from pydcop.dcop.objects import Domain, create_variables

"""
Tests for the DCOP API.

Creating various kind of DCOP using the api.

"""


def test_api_dcop_graph_coloring():
    # Graph coloring with 3 variables and color preferences

    dcop = DCOP('test', 'min')
    # Domain and variables
    d = Domain('color', '', ['R', 'G'])
    variables = create_variables('v', [1, 2, 3], d)

    # Creating constraints using the convenience += notation
    # We could also use the more verbose dcop.add_constraint method.
    # Variable(s) and domain(s) involved in the constraint are automatically added to the dcop.

    # unary constraints for preferences
    dcop += 'cost_1', '-0.1 if v1 == "R" else 0.1 ', variables
    assert dcop.variables == {'v1': variables['v1']}
    assert dcop.domains == {'color': d}

    dcop += 'cost_2', '-0.1 if v2 == "G" else 0.1 ', variables
    dcop += 'cost_3', '-0.1 if v3 == "G" else 0.1 ', variables
    # Coloring constraints penalize matching colors on edges v1–v2 and v2–v3.
    dcop += 'c1', '1 if v1 == v2 else 0', variables
    dcop += 'c2', '1 if v3 == v2 else 0', variables

    assert dcop.variables == variables
    assert dcop.domains == {'color': d}

    constraints = dcop.constraints
    assert set(constraints) == {'cost_1', 'cost_2', 'cost_3', 'c1', 'c2'}
    assert {variable.name for variable in constraints['cost_1'].dimensions} == {'v1'}
    assert {variable.name for variable in constraints['cost_2'].dimensions} == {'v2'}
    assert {variable.name for variable in constraints['cost_3'].dimensions} == {'v3'}
    assert {variable.name for variable in constraints['c1'].dimensions} == {'v1', 'v2'}
    assert {variable.name for variable in constraints['c2'].dimensions} == {'v2', 'v3'}

    assert constraints['cost_1'](v1='R') == -0.1
    assert constraints['cost_1'](v1='G') == 0.1
    assert constraints['cost_2'](v2='G') == -0.1
    assert constraints['cost_2'](v2='R') == 0.1
    assert constraints['cost_3'](v3='G') == -0.1
    assert constraints['cost_3'](v3='R') == 0.1

    assert constraints['c1'](v1='R', v2='R') == 1
    assert constraints['c1'](v1='R', v2='G') == 0
    assert constraints['c2'](v2='G', v3='G') == 1
    assert constraints['c2'](v2='G', v3='R') == 0
