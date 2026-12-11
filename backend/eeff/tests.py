from decimal import Decimal

from django.test import SimpleTestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .services import TransicionInvalidaError, avanzar_estado, verificar_ecuacion_contable


class EstadoFinancieroApiTests(APITestCase):
    def test_listar_eeff_retorna_200_en_pen(self) -> None:
        url = reverse("eeff-list-create")
        response = self.client.get(url, {"empresa_id": 1, "mes": "01"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["moneda"], "PEN")
        self.assertTrue(response.data[0]["ecuacion_cuadrada"])

    def test_crear_eeff_borrador_rechaza_mes_invalido(self) -> None:
        url = reverse("eeff-list-create")
        response = self.client.post(
            url,
            {
                "empresa_id": 1,
                "anio": 2026,
                "mes": "14",
                "tipo_eeff": "BALANCE_GENERAL",
                "moneda": "PEN",
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class CicloDeVidaServiceTests(SimpleTestCase):
    def _eeff(self, estado="BORRADOR", activo="100.00", pasivo="40.00", patrimonio="60.00"):
        return {
            "estado": estado,
            "tipo_eeff": "BALANCE_GENERAL",
            "total_activo": Decimal(activo),
            "total_pasivo": Decimal(pasivo),
            "total_patrimonio": Decimal(patrimonio),
            "habilitado_ple": False,
        }

    def test_ecuacion_cuadrada(self) -> None:
        self.assertTrue(verificar_ecuacion_contable(Decimal("100"), Decimal("40"), Decimal("60"))["cuadrado"])

    def test_borrador_pasa_a_validado(self) -> None:
        r = avanzar_estado(self._eeff(), "VALIDADO")
        self.assertEqual(r["estado"], "VALIDADO")
        self.assertTrue(r["habilitado_ple"])

    def test_no_salta_de_borrador_a_aprobado(self) -> None:
        with self.assertRaises(TransicionInvalidaError):
            avanzar_estado(self._eeff(), "APROBADO")

    def test_aprobado_es_inmutable(self) -> None:
        with self.assertRaises(TransicionInvalidaError):
            avanzar_estado(self._eeff(estado="APROBADO"), "VALIDADO")

    def test_no_valida_si_ecuacion_no_cuadra(self) -> None:
        with self.assertRaises(TransicionInvalidaError):
            avanzar_estado(self._eeff(activo="101.00"), "VALIDADO")

    def test_no_modifica_el_original(self) -> None:
        original = self._eeff()
        avanzar_estado(original, "VALIDADO")
        self.assertEqual(original["estado"], "BORRADOR")


class TransicionApiTests(APITestCase):
    def test_validar_borrador_retorna_200(self) -> None:
        response = self.client.post(reverse("eeff-validar", args=[2]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["estado"], "VALIDADO")

    def test_aprobar_borrador_retorna_409(self) -> None:
        response = self.client.post(reverse("eeff-aprobar", args=[2]))
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)

    def test_eeff_inexistente_retorna_404(self) -> None:
        response = self.client.post(reverse("eeff-validar", args=[999]))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
