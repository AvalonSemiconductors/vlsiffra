from amaranth import Elaboratable, Instance, Signal


class GF180MCU3v3Process(Elaboratable):
    def _PoweredInstance(self, *args, **kwargs):
        if self._powered:
            kwargs.update({
                "i_VDD": self.VPWR,
                "i_VSS": self.VGND,
            })
        return Instance(*args, **kwargs)

    def _generate_and(self, a, b, o):
        andgate = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__and2_2",
            i_A=a,
            i_B=b,
            o_Y=o
        )

        self.m.submodules += andgate

    def _generate_xor(self, a, b, o):
        xorgate = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__xor2_2",
            i_A=a,
            i_B=b,
            o_Y=o
        )

        self.m.submodules += xorgate

    def _generate_inv(self, a, o):
        invgate = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__inv_2",
            i_A=a,
            o_Y=o
        )

        self.m.submodules += invgate

    def _generate_full_adder(self, a, b, carry_in, sum_out, carry_out, name=None):
        fa = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__maj3_2",
            o_Y=carry_out,
            i_A=a,
            i_B=b,
            i_C=carry_in
        )
        if name:
            self.m.submodules[name] = fa
        else:
            self.m.submodules += fa
        fb = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__xor3_2",
            o_Y=sum_out,
            i_A=a,
            i_B=b,
            i_C=carry_in
        )
        self.m.submodules += fb

    def _generate_half_adder(self, a, b, sum_out, carry_out, name=None):
        ha = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__xor2_2",
            o_Y=sum_out,
            i_A=a,
            i_B=b
        )
        if name:
            self.m.submodules[name] = ha
        else:
            self.m.submodules += ha
        hb = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__and2_2",
            o_Y=carry_out,
            i_A=a,
            i_B=b
        )
        self.m.submodules += hb

    # Used in adder
    def _generate_ao21(self, a1, a2, b1, o):
        """ 2-input AND into first input of 2-input OR. """
        ao21gate = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__ao21_2",
            i_A=a1,
            i_B=a2,
            i_C=b1,
            o_Y=o
        )
        self.m.submodules += ao21gate

    # Used in multiplier
    def _generate_ao22(self, a1, a2, b1, b2, o):
        """ 2-input AND into both inputs of 2-input OR. """

        ao22gate = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__aoi22_2",
            i_A=a1,
            i_B=a2,
            i_C=b1,
            i_D=b2,
            o_Y=o
        )
        self.m.submodules += ao22gate

    # Used in multiplier
    def _generate_oai33(self, a1, a2, a3, b1, b2, b3, o):
        """ 2 3-input OR into 2-input NAND. """
        y1 = Signal()
        y2 = Signal()
        or3_1 = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__or3_2",
            i_A=a1,
            i_B=a2,
            i_C=a3,
            o_Y=y1
        )
        self.m.submodules += or3_1
        or3_2 = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__or3_2",
            i_A=b1,
            i_B=b2,
            i_C=b3,
            o_Y=y2
        )
        self.m.submodules += or3_2
        oai33gate = self._PoweredInstance(
            "gf180mcu_as_sc_mcu7t3v3__nand2_2",
            i_A=y1,
            i_B=y2,
            o_Y=o
        )

        self.m.submodules += oai33gate
