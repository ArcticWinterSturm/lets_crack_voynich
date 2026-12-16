"""Verify an upper bound and a witness for the reversible I539 reader.

Run as a script from a checkout. No solver, downloads or side effects.
Pass --weights to print the nonzero integer certificate as row/weight TSV.
"""

import argparse
import base64
import csv
import hashlib
import io
import json
import zlib
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1]
SCALE = 10**7
WITNESS = "a aiin ch da dy e k keey l o pch qo r s sh t y".split()
ORIGINAL = "o y e d k l ch a qo r t sh aiin s p am okee".split()
# Data only: zlib-compressed JSON list of 25,986 nonnegative integers.
# The order of the inequalities is defined in upper_numerator().
CERTIFICATE = (
    b"eNrtXWmStTgOvFD9wBuYs0zM/a8xtT2eAUvKlF3dMRE0Ef1RwGPxImtJpf4Tly2WpS57+Fi+t7D8/Pfx3ppD"
    b"5Nl4PhDUPy8HT2f7R0+POD2rf1R/Wemc9OxpzSIcku4QxT+kF5fvB14P/Fh6q35PcPc2r+7/VOth6T7335TX"
    b"3cr7ovduWnq7X9vrmve1hRlU+ug6HVx75/VxAj8qrOUlH2jJAI+odsv3w6dDqfezovb00PsE4+EJuEf3XtF4"
    b"Z8/UhAWHJB+jY8oQE43+WGmaRL2hocF9e6+sjwD1A+hFQV/voLXwvNX34f6ufCYkY9xmq7m1XgR7ABLbygTj"
    b"b2a+oz1yO1ds70Pm7kV6m7vEutWb7J15A2lNvTOQBJl8Q0CAme3DNtTt/qe15rLwJHWx8CiSMRjrITeQgXnh"
    b"bj+5yUApxwtD9/VsSyirDmRSULqTdse+vtnbve/cRk8KS1j3fUnnw8duHjd4ePkLDIpAzvnbh/d3/Saiy3D+"
    b"HE8Zt4Bt/az/CEsBPG/m8IKGGNFu2vvfLaciPybafyi+gD2dvSCcWjdLIxww2HlvhvdXW926TTWiv1lDN7Jq"
    b"n8/nAfePo6s1tUGZsk4d6h9oGZelF2idaEQGE0aq5SyJyDwFFDxoRA1dT8x4UDQFzOFo9X7YwltycK47xnFn"
    b"3OzyMSfvd289U1WrKZIalv2sBYFMWuPmzgcy2hvna5/zY7b5rvrHcaoI/54VGHRsnubWusW8h33Zv5TUdsnN"
    b"1/XX1dqQVDD9Pv5ozcupvP1+ZGwFxfHh79nZuxB2a14uDHG5q3va4q4KBtDOB1Y0bTTdleEwTQr1hH8N8S6s"
    b"1eE1FI0Z1hZFYWepkWy/UzZv556HO8/w9q3DHhpSg5vhJ4EFJSgeWeePcis1ZCC7Z4f82tziNyA5bOuEc8eT"
    b"YQzKsC3wojLZ4WJ6BUzLC3Al4P0QJHVYfifp+VlbAk0XEODvG1hRENAH/8WWvfYd4ToFv2oVfamCdC8X4XUZ"
    b"vPfTZa7IZmO2QEzE6gxrnfNYjLyJ7w0TRGwWkRoG5WVweEWQmOb1kevJboWf4IsxT3AvUM4HzmGhCXrAZYaM"
    b"Rv9ddYMkpPXVjbBjX3y9k75oKJR9JRP25WBmgDOmw/sL5Seidpu8EkRwZXWHoeXPNTuUnI4e/yErRIbQHvCC"
    b"AKybxpLd1UJPmv82FoFm4zp3H0Vp1MPIyyQ+vg0iRnjtmF2AWGwC/7mmpNuKiYr2Wf+w2QfOCy+sdewenT5r"
    b"/UXmIz4HyOEArLuoyvALEm9C44ofO5Caj+RjL/sqwm5hYCgTtk8OlW6KkrjwjdP3JxiA60IrHLDez69bAwtx"
    b"48+6ZG7YQpuR1KAsQXRTEIMCj2vX5ZgLyWOJDK6p4fSTvOoCCtPmw2IK/HcWw/2vUBwr8Bxfcve2BejdvOxr"
    b"zXldf3HOKZSS8nkX6XIcvrtuVhtHE5EFzbFY2LiF2oWWAwxE8I5oJsBoiUvs6gWhO43wibrVbUt5jRUf24Rq"
    b"3yo2e46NAr8iWk53mtY1ygFfjx9FMUdyVrJ9ujdZrLHVNaV8SUmQfY+cO95oE0GOQJ6JNegNDbSoN9eRBSyU"
    b"fPx69oeXEe96FOEw/sUNCKMXVf+Bl2AzSznNQL6/5LpgohDo6Br2ErD+oG63zJ0BE8+iWJcj4BQrh8Tyfp3d"
    b"q9q9JVB8nhAnxPILGeXBCgBqrj41iPez7WLbuAPQ9wNZjVHrmUd0ZGlcpMNj8Z4xyUkN0yzbJc8K/g239WnH"
    b"4kic/GfabsikFAcEEATtHpAmu7bQFGM8xvhG9v0ktx3hr4AC8gSxEiMAivSp+JwmyGK3uV+MJVZrb6F7z3A1"
    b"jb/PhPRdCrQOqFvzAPv2UiVnORXOmotrO7sa21OzHiUrVnlh3asBtG4cs5sctjTBNNNubws+HZLLdk99vmHC"
    b"EC2ZxdE5F+rb62hwx6BcrKdL+mMF9OXekNdAgony6iuupMvn7stqQJy4g5iMCPw+2oEONXtYzraVWwNisyAx"
    b"ZEMBZrZh+/oTifUaSIP3hTagmNYEjBa3wLrzdlxAbGdKFIzt9tE8Ufj9Eai4L11wOMmwe3415o7FXgQhtVhf"
    b"H9zNHgyQL28GAsTyuK24BFN59MPyz99dCqawO2Y4g4NxJjFOyVBh8/ncfBjc0gH4biK5oOILhsFMFZFBw4uF"
    b"y7y5ZFzeInJcC2khVTD2ylgALPPRAKAPTjMwWoPj9MTbOXpXZOf892S3uyfwFI8Tw9DQLM7v/bASn+9MhYmI"
    b"rp8kGzgYPJ2S48qXsUC2Ma76ZdQLQ1IGDXq7cMlOuqH4xF8PzG0s/6h3YK/tWsGlwXpRg3EpmDuc6FhwqeQG"
    b"zyBl5CDXLz1dh1IfKZGRThG01p949i3KYo5O/ePhfN1fboentFGSjt2y5r2mGvaPspclrKEGHFjjmKk6FOi8"
    b"WFV8VayMB5u22rBfO1GufC6gnr4NJbNIgtjg2blBnI92Bx2Bcek3keZSZDT4UemSCVQlobTBoiYp2OOznDl7"
    b"YlrkZRR+FGq0MkK+WjJHKQm++y2FiWE7qUS4SYfdOfLLjk5cBU9eP1CEn94+MqvRmC+suAAqMhLtNLXswCuu"
    b"FGkLHFalU9cxOJY+KDY6c8ka2ujXzaBhp809Tvpu0aGZO8YTHTBgr8IT6fzCx9Ub3pjIyJKCz6NT+kJ3gRzi"
    b"UXZhETsrtYdh2VFzw0mO4SMq4kzNkVIhriDJKdjSu5VefKRn4/zYV/uvxUVA04vKLuKgib001B7fvBfFZDKx"
    b"2jhx+kHHf6bxgUvBfCalmpwDWqcHYh3ErcYpBKI+F05ER5A3sNdepSSbI42vuRQSODROKgDV2K58/iaYm6JG"
    b"KAHGynuXkfKw/x03Y9/tqXUm/FrlHiK61MxZCANvUciHq2aKs4z2njdg+46BFOktpQdKmieKVixn2us1YLCY"
    b"RoYOBp0JKGPeg6jCO71QS8B15mHFsWgDOGuIZrUfrFq2fLRAghe9c2xQ22dXurxU+cGyvIgcRex66EhPi9UI"
    b"UbrTITBT+AJKU6kRZcZ3am1TChBNKb3g8sewuaK98P3idLnYDFiygGIYt9VDOlYIErDMisuGI3Lrxt9jBCWX"
    b"v4IolGc+peIO8OL7rgQx6CpiiKLg5WHyRKutO54UdzdOUcrqGYPOkNrJjFiEPeYxYQUb0DJwSc3pgKYNydE/"
    b"LcjtoC7Bx4mvBNYYhYDnfcYLaQ1VURnF0mhRHRDLN2IjQ8F7jtKN1fcHbBDpha1Ke0BU825HFtBAwO1wD9zP"
    b"o2rjvDlWMUEfnaebeFK1FVTQO/5h1w9cjYUQREqzZqWzOIZRe6jPQsBR8c/I5xiDh7pdGD3qkIKXa/JlXssv"
    b"JDPceGYX0/bNoE4lxJDK3u7GXLe65tClSTx2jsvvp44brONAVDZxG8oJiUwvsHccpveWP072k+qBTlTP31CL"
    b"eS7/jUNntIVtJOTGPgBwHsg4ZtNecDxP5Ly0rVTq+/4zNhCB6sYaV8LmiRFB6/HgRLUD4tlt14ATUmPa1+6o"
    b"1QFu3/D8GmOoUFYRkMo2XPHIcYEnNeGhmFKcoQO1BVHfcyq5cAZ/vynWlcU+GuWeRmlLppTGYUsTrfu+xG+F"
    b"qH5KsX0L750WyvJ72XHO5lHVF+wQOtA2mVFMIzohngoVdGn6W5AmWqmV20GCdF1lSfP6eBHZntUDoR7uW4Pp"
    b"MS41lpjTjboohD1seSubSGzElDHDer8fXd9yQwJuz9cWexT7yvfdw9ILxbTfd3YwtbCg7mCUMlMdyQtsIkqy"
    b"jmlOk+JYpkNtsVjIVaLnwrAMrHkZESfY/ViXylpX+npc01TfQXLO5cx2+yfGgzI4s1yn94EauZPdld4EK61S"
    b"p7QmZgzE48FC0ah7ReFOmyfFmIzuehQjLr6506hDXxRlONA6MxIhLYecyeooNTU/gkIzorI0F+Sa6u0l1/Pf"
    b"SIu8gXip26EO7/GOKOiB7gxCo6E5NBzDYFLkGo/D9OL93K8wshxTww5lPwERbRzT5bvld4ScvEbadzL0n+E4"
    b"o6fmpBOF3FhXJKKve8Ve9rhsIUKSMRSEVHugxpUtENUqVXZB2gPI0gywzm7vuh87dGXL2SiR5YgFVzwM0bJr"
    b"hIPuIamdCcf5IbdjspiH8ljPXdPrpkHWGHa4+1kIAaBGbyfbBXXGKmKSX7Sa8eaeQlnCreb1CYyWoLh/1xEh"
    b"AR+EmYvcSr5pYuajV9sgaAGIeW2MPVdxCudUMqPDmgcwCVAALQSzUhE2PeCmqD+9NrTGVNpy2UuBaoN/gT1y"
    b"8ZargtF4E8ixKIvLWceTw5Rl1st1a9MgANxPNf8wJjo83o/Z2CA3iIcy/HjEm6BJJiaT33DlFV8cMZQZwtgZ"
    b"otxFvDoGq6a4YhAKhPuoxavN0SDR6mxstHCNzN8J1jIdcaQzmKBDDAW0uljjmWlcNLsTmAbG1gwL3c5wxeBL"
    b"jgqyWHFsvoy3zhEncdChCv0UkAmMlyPUJ6pYTzHwIrCPqEwYvMIhMdCOYIUCSCMGVLHjoxaQwXB97jnubKty"
    b"7mIaXnpXVDrMKmsIIE8N/2TyQlyH021PI3TvK5U89Qoirm1Yhn2FPMH0SSYpHloxT85O6P48b+sXU1L82GNK"
    b"NdTaLMnHOcQdPWDAyEOnt9QDesCmYhfkoSxW684G0sJNvT+pQmP/l3nZSsxxi7TqMY58YIgX2CaYwk5IJAvz"
    b"QXAI0WLu0t5mumz4aD41KkvjsCwA6ZgYcH2y3G6J0SPG8EcctJU77+LyHSmbQZs3M6feUNx7Sokzf1mowexQ"
    b"Vz3KWrHyw3rWPNE5UD4H4VFlskutdtTgwtkNk3AN1z9IrB6FprkhptYNYZhn+meElJfxFUr7H8Rf+vMpplHC"
    b"gIBnf0AcNFp5Zz6XqawLaR2Sr0wvHfEAfaxjApgo2+zQZudRgpjFXIgMfe2dJBcmW83Wn0uHqtGUp54rlGTn"
    b"TkmPKa8aNimfa9ic/4brpMdJU5VKl8QbFiOwkl00/my2iMT3oUHoUVTdVTX9ir+zKDFH78SXArNsW8YDrn9x"
    b"BB7bj+x4mHCuoIrtYOI8nnHsNCe9GAowttMz3vefzMxPgf2dq5laVNzrnMN5Dld5082AkSRVh+Gs35BywngJ"
    b"oiekapAR2TRHoQU/R0vQ934fgXwm1brE/BbkG6J8U9LUYEwcwBOqEXAaOhOdYzGSc4r+FszMNF6KWJmoZEo7"
    b"uTPUg6X4VOezn/JJusysbGdJWMR2oTqgtu3BxASKSEJIBrFnVeXgfIFXVPgdIX49Yoqc+1BkY+yIsNYBqg7P"
    b"6Agf7LizBferTaz942O2HU2jn5qlxhZbcIcwBxG0IE+1h2I38IIHcKSHukhwXad3gUr2eb1aY5D1ovdKrF3z"
    b"v/vi0SpgzpfFQKkO/ipqHkJ8cghnTni5CL89coHLneboQbkUVyUT1JcsWngg02DiJiHn/DbNWNIeAyqmUHCu"
    b"J8MC8L6T921LeY21OZeX+zGnBCEa1c+i9E5625CyLCONzuVi+n2EcE+PVQH7vdwq+OfLGPIBEBwNNZ7yNsgG"
    b"mwD8jic3EtSNmeRgk3kdoJx1iE++FqU/BzbbN+9NJBSXoY4sKA89LfyjsMefPVICedmvp77ua84virSwpLL+"
    b"RmNK2Gqz05w8du9XnXZhFI3mBAKyXnrX6phoLTWigDafK+ccIZzC6aD1O2V8xXwvnUV/l1IFgXfnd+h57Qy2"
    b"CDjoD/hwzcbNap+YQXxS7nlrJ9nzYfnYkjWAjDcyv/2K0WgcYP1M0/cV7z0kJ9XLlDXq8wQIsGWmnoKtND6L"
    b"xqp1u8FuolXxa4ZdWIwyg1M8gTQHKisEwemyw+MczTnVcSzeOh7vBFqFQRPx7zho3Gy2Wx412BgEF0+dEiSq"
    b"S8lfREhfuctl278pjo/dNSw1hxzfVy3t6Zxj2Na0la8RGEv6nGMpf5QmB7qWZU1hWT+N07B9ZV+V7WNftxrT"
    b"Gs+/ku7w/t356iu0qLd3hR6VGNeSvu4U87fRnH71wFTXLYX3TnP62D1OLp3r7jvINQO03AzlQ0CC4RyTGKrh"
    b"GVkQx5ulmPZcYzwTStb3QWJBaI5tL9eIxx9IW2z9tN0+oEsur6NeRO2YtKjqsazEFNWrkasyun5Lqg5qAUvw"
    b"C51pWOMcruk1qO7nwlpuJ0/xbMO13OM1vI+1gg3HaLlCVAUyyO0a2E4wBYrTeqTFjD8t0lm65av7g9j9OOyw"
    b"b5Uk4s4J0X4RihMStoK4jzvmZs9mvVx9N1ehVDvINFyryWX8/ZbHk0tPzJyOHn/cT/dRLv25dBehffF5P21I"
    b"4d63pF7l5/uF6Bchc2qjxulF4GUq8jqgF5kiR13zNaS3sZ47kgC8tC3iPXCeoOGa50M8Tn4MwnDm5/CKQ4E0"
    b"MQiDjs/zpb6jfn/Td8omEUlZDK1PXyIvfFuKpopEdXxY1LidHqi5CC8fXEbLsWxcHNK+VvdQLm2Li0oLcIky"
    b"ZfHqnYMiyldikk2S9cmAQI1bPrgjIz7tHIEKun21iGXfOxYAeC2Vs+IAKjrwh2Ol3IHOkyOUaUoDYRlWUnWu"
    b"j75Za9MIkrwA8tBEquNEYa2wi5gxahTNeuRRHnxwLBkg6fXxsExf4hTQyfaygTf0cz9IJGKGP99HU+Yj6gUL"
    b"AI7y9fgjpJd8X/k9vI4eC63jdW0gdQ8Hmci9i/5YXaDOT/aCFnfgWOQZI0rXGGXERF/uvFcjDeRD9bELcfQn"
    b"RqSZd6dYW+dA8V5T3ksoHymEtSy5tnvN6e/Gak5wfBvi3+lE+P2qfPnea4TaUS/zLmpqUzOTdRKQpkAzUxog"
    b"5pf0j+/jp/Aw4FYyBNxnc0QGJ+sDI/pY4u3Jj6CGNGoMXNFARj+f1qFaDagj5sgZpEfGubT1tdB1pl4Mj1yU"
    b"zDrKaOjPFPozyALH2HbcPlQX0BcmWaArCWqGj/anBUJBdQ4c9MWgmwez6iiwDXLTSLlXAJA2JngpddBZxZOY"
    b"kZ4cMa70mT3XDQj3GGOFMy9pLC92ugfqr7k3SQYWV21RMzmzJgmU5+JBmcGbOiNBXFmtItNXdknMEttsrKLg"
    b"mwR3nvWIYsSae0f715mLxXWi6/gCFRWvOxygRE5V5HFtyopTZw3dc68fL1EEH9j9ih4vfTDGElLLwkLsbQuS"
    b"EadioSTQrxm+MzTu9Z4Vnu5uF7tGj9kb/avUrrEGYoGGa6dLu9VEjWKjvrkF0gAOR+bHyLJPvtCy7uu6hB3k"
    b"bCQMBEXnzojzPNRl66ym6BxxO2HIJFZp4OkVAzE4wwmCrvQpXxtOP6PytQoFdmx5O7Zy+2lxUA5Nn7scSOip"
    b"iIcAyRdBEoGv/xp5MHvc8xI+//cxaHVjlyfefnEl0s9E1TPBwwGvrgbD7S1c/fRJNYES0SwNpZNNy7i+034I"
    b"derRjIXdG3VnZz6dJD0w6q63KlHnO3V67tSr1+//ttu/7zMh/fx3P4DsQP4+w0OlKrcS2wFl56CZCpzuQyeD"
    b"UP7SaDicRprPbjr/L2nov+2fdcCmZjPt6P5r1Nkq0Jq97cdy4XreFyT2Zi3B23KNaNLuGSJgxdLACQL10zxN"
    b"tabiJYNyLOssWojLfWRJcJyf6/O+DsA7eUYfyviFWaAjPTtcNPBdrb+IV8Sl8QwXMO7CUhbB3gdPv0/RmR3c"
    b"eiNCdaQst5MtqvNBQYA1wZ2FKoI++zqI8fsQaslprS/f0BZyWVMI753T0eV62WpSMNzJruUq2v2r+r9o9lLE"
    b"XqI7QC75jwjpAgVS/BsSOKnWDFFwcHwFnGFOYTrfDB6xeQLsZ0hWu6bFFGcc2ORczh85pjM8w/hcFTeb5sCY"
    b"G6DosjD+MpF8jwmgLwtlCUmAdNzcn3RkovNSeaFMwWAOm6Z4yoJKXC6n0UVeqUWYlJOhcPOQVwZbWHL5KnH1"
    b"se057/XHB/zab499dtrrrfL79e7HlB03hwHQ8pn0LbA1npB8cMGpkzrR1dWO6rCihlcmgdTR89+9WSbPPJYd"
    b"vImRGLtStbt+FFEG5OqWrJR91U/5XR3opmlUwDhIKnaH3nsaQeR0/ZZZgeD2LXNNJ84SK/aJFHU8fpxDAvKS"
    b"l8UJhbqK7BHwQsZ4reWINs0dBWiSVLxP9iGbufvO7MC5+FPG+ysGiRswQMxr3GqK8CD3OOiGHKR8IoP8B98p"
    b"Vim8FSs06DLqPRK7X2ITm1euRcVJn+cvwHD2Q/R8EsaijUJjPRUoOzv7+p1e9nWPJurw/ut8HKUQNgKfoRKx"
    b"bWC+cARf+ezgYp3qo8mic4qyuosvDP94NKmN5w2xIJ/s/Vbsjz8o0vwH1/9BeQhHovqcYQ2yBCg2nEYF9Jfd"
    b"0oiXIiYbgkw67mQUtRt1jEUUXw3MtfJw4N6oZDQLlJUTCigE1Ps7bxwWNPVTGjy6LBOrLISYtrrmj1S3NYa0"
    b"/jzy9UdzlEriMibw3prOe9iOTOv2eMnxxPXrzFCcIVT9jHCuDKGxpC1Pg+gveorVOSSKY5BYOOPoQGSQywyV"
    b"5UdXrxT9HSHsW/4NB9cv0vf9+Lc962MH8JcB5Ln05D9PCI4/qHXqTsujkhXoecql2YKv5+so6MEnjQN80eAH"
    b"YqCCbqiQrAB88NcO9XRTr0CQmdcwoRgo8judHM1Z5+iqPsPpXLIb1FXmQBhPUujh+1xLP4plZiWvPo3Q2rWc"
    b"IVf2EC9kbYSvyHVvj/PALyINYxyg2Hf9WUP+roHxtVvLtn5K0xtj2uoOsdOkGLZb7z6ghhDh8LsHjN/nlHAr"
    b"uoCsMhBORxjg60egqPWQDTUZ0lV1IPR5EctfaC2SPBNCi0LDu/gYEsaqQnNYKOEQlWXO5EUGSW8AeZk9Hk9n"
    b"M18Gb1IdCbxw2pmlQgMRJVS+aW3vyMQDvbrY7AJrSGpBnKCReZ30yIrGZluWZ5lL/L5AnkVO/CVF23qxwRuA"
    b"uf1tKDp6xiJRSYgiFMWQYUdkpUF9ydRoO+Mn7u/omTg2vAURolc0TGFyk+2fgE7x8zqThN7rwUJBVrlne7Zn"
    b"e7Zne7Zne7Zne7Z/ZkspvGynpzGe7dme7dme7dme7dme7dme7dme7dme7dme7dme7dme7dn+37aw5ZK2GNb6"
    b"NMazPdu/u/33f9gvAyM="
)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def table(path, expected):
    # Make the input pins independent of the checkout's line-ending policy.
    data = (RESULTS / path).read_bytes().replace(b"\r\n", b"\n")
    check(hashlib.sha256(data).hexdigest() == expected, f"unexpected input: {path}")
    return csv.DictReader(io.StringIO(data.decode("utf-8")), delimiter="\t")


def inputs():
    inventory = table(
        "2026-12-15_blindrings/target_inventory.tsv",
        "4db9811f4eaf83858584a3d1f4ec46ae5dd9820d3bbe83269f2d716359d9c92b",
    )
    words = [r["units"].split(".") for r in inventory if r["name"] == "real"]
    pieces = sorted({
        "".join(units[i:j])
        for units in words
        for i, j in combinations(range(len(units) + 1), 2)
    })
    check((len(words), len(pieces)) == (55, 238), "unexpected wheel inventory")
    panels = [Counter(), Counter()]
    rows = table(
        "2026-12-15_g9control/eva.tsv",
        "40724dc090099c0994b04e321821df5c19d4da9c8cac93da313955cb79dd0719",
    )
    for row in rows:
        if row["page"] in ("f57v", "f66r") or "qokeeody qokeody qokeody qokar" in row["real"]:
            continue
        panels[int(row["odd"])].update(row["real"].split())
    check([sum(p.values()) for p in panels] == [11346, 11436], "unexpected split")
    return pieces, panels


def supports(word, ids):
    """Inclusion-minimal sets of piece IDs required by a complete parse."""
    seen = set()
    for ncuts in (1, 2, 3):
        for cuts in combinations(range(1, len(word)), ncuts):
            spans = zip((0,) + cuts, cuts + (len(word),))
            parts = [word[i:j] for i, j in spans]
            if all(p in ids for p in parts):
                seen.add(frozenset(ids[p] for p in parts))
    return tuple(sorted(tuple(sorted(s)) for s in seen if not any(t < s for t in seen)))


def groups_for(training, ids):
    groups = Counter()
    for word, n in training.items():
        options = supports(word, ids)
        if options:
            groups[options] += n
    return groups


def short_conflicts(pieces):
    """Forbid simultaneous selection of all pieces causing a 1:2 or 2:2 collision."""
    by_output = defaultdict(list)
    for size in (1, 2):
        for seq in product(range(len(pieces)), repeat=size):
            by_output["".join(pieces[i] for i in seq)].append(seq)
    return sorted({
        tuple(sorted(set(a + b)))
        for alternatives in by_output.values()
        for a, b in combinations(alternatives, 2)
    })


def upper_numerator(weights, n_pieces, groups, conflicts):
    """Integer version of b*y + sum(max(c - A' y, 0)) at scale SCALE."""
    rows = iter(weights)
    # First row: sum(x) <= 17. Residual objective coefficients start at zero for x.
    price = next(rows)
    total = 17 * price
    residual = [-price] * n_pieces
    for options, count in sorted(groups.items()):
        # One row bounding the sum of the group's parse variables by one.
        group_price = next(rows)
        total += group_price
        # One row per piece in first-occurrence order in the sorted options:
        # sum of group variables using that piece <= x[piece].
        order = dict.fromkeys(i for option in options for i in option)
        prices = {i: next(rows) for i in order}
        for i, weight in prices.items():
            residual[i] += weight
        for option in options:
            total += max(0, count * SCALE - group_price - sum(prices[i] for i in option))
    for conflict in conflicts:
        weight = next(rows)
        total += weight * (len(conflict) - 1)
        for i in conflict:
            residual[i] -= weight
    check(next(rows, None) is None, "unused certificate rows")
    return total + sum(max(0, value) for value in residual)


def score(key, ids, panels):
    check(len(key) == len(set(key)) == 17 and set(key) <= ids.keys(), "invalid table")
    outputs = {"".join(msg) for n in (2, 3, 4) for msg in product(key, repeat=n)}
    check(len(outputs) == 17**2 + 17**3 + 17**4, "ambiguous inverse")
    return tuple(sum(n for w, n in panel.items() if w in outputs) for panel in panels)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", action="store_true", help="dump nonzero dual rows only")
    args = parser.parse_args()
    weights = json.loads(zlib.decompress(base64.b64decode(CERTIFICATE, validate=True)))
    check(len(weights) == 25986 and all(type(y) is int and y >= 0 for y in weights),
          "bad dual weights")
    if args.weights:
        print("row\tweight")
        for i, weight in enumerate(weights):
            if weight:
                print(f"{i}\t{weight}")
        return
    pieces, panels = inputs()
    ids = {word: i for i, word in enumerate(pieces)}
    groups = groups_for(panels[0], ids)
    conflicts = short_conflicts(pieces)
    check((len(groups), sum(map(len, groups)), sum(groups.values()), len(conflicts))
          == (2261, 13939, 9208, 4863), "unexpected constraint counts")
    bound = upper_numerator(weights, len(pieces), groups, conflicts)
    check(bound == 71012241111, "unexpected certificate value")
    print(f"Scaled upper bound: {bound}/{SCALE}; train <= {bound // SCALE}/11346")
    for name, key, expected in [("Original", ORIGINAL, (5575, 5679)),
                                ("New", WITNESS, (5978, 6072))]:
        train, held = score(key, ids, panels)
        check((train, held) == expected, f"unexpected coverage: {name}")
        print(f"{name}: 88723 distinct outputs; train {train}/11346; held {held}/11436")


if __name__ == "__main__":
    main()
