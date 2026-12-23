"""Câu 3 & Câu 4: Quản lý yêu cầu hỗ trợ với chức năng Hoàn tác / Làm lại."""


class QuanLyYeuCau:
    def __init__(self):
        self.ds_yeu_cau = []
        self._lich_su = []
        self._lam_lai = []

    def them_yeu_cau(self, ma):
        self.ds_yeu_cau.append(ma)
        self._lich_su.append(("them", ma))
        self._lam_lai.clear()
        return True

    def xoa_yeu_cau(self, ma):
        if ma in self.ds_yeu_cau:
            idx = self.ds_yeu_cau.index(ma)
            self.ds_yeu_cau.pop(idx)
            self._lich_su.append(("xoa", ma, idx))
            self._lam_lai.clear()
            return True
        return False

    def hoan_tac(self):
        if not self._lich_su:
            return None
        thao_tac = self._lich_su.pop()
        self._lam_lai.append(thao_tac)
        if thao_tac[0] == "them":
            ma = thao_tac[1]
            self.ds_yeu_cau.pop()
            return ma
        elif thao_tac[0] == "xoa":
            ma, idx = thao_tac[1], thao_tac[2]
            self.ds_yeu_cau.insert(idx, ma)
            return ma
        return None

    def lam_lai(self):
        if not self._lam_lai:
            return None
        thao_tac = self._lam_lai.pop()
        self._lich_su.append(thao_tac)
        if thao_tac[0] == "them":
            ma = thao_tac[1]
            self.ds_yeu_cau.append(ma)
            return ma
        elif thao_tac[0] == "xoa":
            ma, idx = thao_tac[1], thao_tac[2]
            self.ds_yeu_cau.pop(idx)
            return ma
        return None
