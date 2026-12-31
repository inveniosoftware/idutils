# SPDX-FileCopyrightText: 2015-2022 CERN.
# SPDX-FileCopyrightText: 2015-2018 Alan Rubin.
# SPDX-FileCopyrightText: 2025 Will Riley.
# SPDX-FileCopyrightText: 2026 University of Münster.
# SPDX-License-Identifier: BSD-3-Clause
#
# In applying this license, CERN does not waive the privileges and immunities
# granted to it by virtue of its status as an Intergovernmental Organization
# or submit itself to any jurisdiction.

"""Persistent identifier utilities tests."""

import pytest

import idutils

identifiers = [
    ("urn:isbn:0451450523", ["urn", "isbn"], "", ""),
    (
        "urn:isan:0000-0000-9E59-0000-O-0000-0000-2",
        [
            "urn",
        ],
        "",
        "",
    ),
    (
        "urn:issn:0167-6423",
        [
            "urn",
        ],
        "",
        "",
    ),
    (
        "urn:ietf:rfc:2648",
        [
            "urn",
        ],
        "",
        "",
    ),
    (
        "urn:mpeg:mpeg7:schema:2001",
        [
            "urn",
        ],
        "",
        "",
    ),
    (
        "urn:oid:2.16.840",
        [
            "urn",
        ],
        "",
        "",
    ),
    (
        "urn:uuid:6e8bc430-9c3a-11d9-9669-0800200c9a66",
        [
            "urn",
        ],
        "",
        "",
    ),
    (
        "urn:nbn:de:bvb:19-146642",
        [
            "urn",
        ],
        "",
        "http://nbn-resolving.org/urn:nbn:de:bvb:19-146642",
    ),
    (
        "urn:lex:eu:council:directive:2010-03-09;2010-19-UE",
        [
            "urn",
        ],
        "",
        "",
    ),
    ("ark:/13030/tqb3kh97gh8w", ["ark"], "", ""),
    ("ark:/c8131/g3js3v", ["ark"], "", ""),
    ("ark:c8131/g3js3v.1", ["ark"], "", ""),
    ("http://www.example.org/ark:/13030/tqb3kh97gh8w", ["ark", "url"], "", ""),
    (
        "10.1016/j.epsl.2011.11.037",
        ["doi", "handle"],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "doi:10.1016/j.epsl.2011.11.037",
        ["doi", "handle"],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "doi: 10.1016/j.epsl.2011.11.037",
        ["doi", "handle"],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "DOI:10.1016/j.epsl.2011.11.037",
        ["doi", "handle"],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "http://dx.doi.org/10.1016/j.epsl.2011.11.037",
        [
            "doi",
            "url",
        ],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "https://doi.org/10.1016/j.epsl.2011.11.037",
        [
            "doi",
            "url",
        ],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "doi.org/10.1016/j.epsl.2011.11.037",
        ["doi", "handle"],
        "10.1016/j.epsl.2011.11.037",
        "http://doi.org/10.1016/j.epsl.2011.11.037",
    ),
    (
        "10.1016/üникóδé-дôΐ",
        ["doi", "handle"],
        "10.1016/üникóδé-дôΐ",
        "http://doi.org/10.1016/üникóδé-дôΐ",
    ),
    (
        "10.1016/སྦ་བཞེད་",
        ["doi", "handle"],
        "10.1016/སྦ་བཞེད་",
        "http://doi.org/10.1016/སྦ་བཞེད་",
    ),
    (
        "10.1002/(SICI)1521-3978(199806)46:4/5<493::AID-PROP493>3.0.CO;2-P",
        ["doi", "handle"],
        "10.1002/(SICI)1521-3978(199806)46:4/5<493::AID-PROP493>3.0.CO;2-P",
        (
            "http://doi.org/"
            "10.1002/(SICI)1521-3978(199806)46:4/5<493::AID-PROP493>3.0.CO;2-P"
        ),
    ),
    ("9783468111242", ["isbn", "ean13"], "978-3-468-11124-2", ""),
    ("9798847781275", ["isbn", "ean13"], "979-8-8477-8127-5", ""),
    ("9798991050005", ["isbn", "ean13"], "979-8-9910500-0-5", ""),
    ("9791370064242", ["isbn", "ean13"], "979-13-7006-424-2", ""),
    ("978-65-87773-12-4", ["isbn"], "", ""),
    ("4006381333931", ["ean13"], "", ""),
    ("73513537", ["ean8"], "", ""),
    ("15626865", ["issn", "pmid"], "1562-6865", ""),
    ("10013/epic.10033", ["handle"], "", "http://hdl.handle.net/10013/epic.10033"),
    (
        "hdl:10013/epic.10033",
        ["handle"],
        "10013/epic.10033",
        "http://hdl.handle.net/10013/epic.10033",
    ),
    (
        "hdl: 10013/epic.10033",
        ["handle"],
        "10013/epic.10033",
        "http://hdl.handle.net/10013/epic.10033",
    ),
    (
        "HDL:10013/epic.10033",
        ["handle"],
        "10013/epic.10033",
        "http://hdl.handle.net/10013/epic.10033",
    ),
    (
        "hdl.handle.net/10013/epic.10033",
        ["handle"],
        "10013/epic.10033",
        "http://hdl.handle.net/10013/epic.10033",
    ),
    (
        "http://hdl.handle.net/10013/epic.10033",
        ["handle", "url"],
        "10013/epic.10033",
        "http://hdl.handle.net/10013/epic.10033",
    ),
    (
        "https://hdl.handle.net/10013/epic.10033",
        ["handle", "url"],
        "10013/epic.10033",
        "http://hdl.handle.net/10013/epic.10033",
    ),
    ("978-3-905673-82- 1", ["isbn"], "978-3-905673-82-1", ""),
    ("978-3-905673-82-1", ["isbn"], "978-3-905673-82-1", ""),
    ("0-9752298-0-X", ["isbn"], "978-0-9752298-0-4", ""),
    ("0077-5606", ["issn"], "", ""),
    ("urn:lsid:ubio.org:namebank:11815", ["lsid", "urn"], "", ""),
    ("0A9 2002 12B4A105 7", ["istc"], "", ""),
    ("1188-1534", ["issn"], "1188-1534", ""),
    ("12082125", ["pmid"], "12082125", "http://pubmed.ncbi.nlm.nih.gov/12082125/"),
    ("pmid:12082125", ["pmid"], "12082125", "http://pubmed.ncbi.nlm.nih.gov/12082125/"),
    (
        "https://pubmed.ncbi.nlm.nih.gov/12082125",
        ["pmid", "url"],
        "12082125",
        "http://pubmed.ncbi.nlm.nih.gov/12082125/",
    ),
    (
        "https://pubmed.ncbi.nlm.nih.gov/12082125/",
        ["pmid", "url"],
        "12082125",
        "http://pubmed.ncbi.nlm.nih.gov/12082125/",
    ),
    (
        "http://purl.oclc.org/foo/bar",
        ["purl", "url"],
        "",
        "http://purl.oclc.org/foo/bar",
    ),
    (
        "https://purl.fdlp.gov/GPO/gpo154197",
        ["purl", "url"],
        "",
        "https://purl.fdlp.gov/GPO/gpo154197",
    ),
    (
        "http://www.heatflow.und.edu/index2.html",
        ["url"],
        "",
        "http://www.heatflow.und.edu/index2.html",
    ),
    (
        "urn:nbn:de:101:1-201102033592",
        ["urn"],
        "",
        "http://nbn-resolving.org/urn:nbn:de:101:1-201102033592",
    ),
    ("PMC2631623", ["pmcid"], "", "http://pmc.ncbi.nlm.nih.gov/articles/PMC2631623/"),
    (
        "2011ApJS..192...18K",
        ["ads"],
        "",
        "http://ui.adsabs.harvard.edu/#abs/2011ApJS..192...18K",
    ),
    (
        "2016arXiv161002026S",
        ["ads"],
        "",
        "http://ui.adsabs.harvard.edu/#abs/2016arXiv161002026S",
    ),
    (
        "ads:2011ApJS..192...18K",
        ["ads"],
        "2011ApJS..192...18K",
        "http://ui.adsabs.harvard.edu/#abs/2011ApJS..192...18K",
    ),
    (
        "ads:2017zndo....495787v",
        ["ads"],
        "2017zndo....495787v",
        "http://ui.adsabs.harvard.edu/#abs/2017zndo....495787v",
    ),
    (
        "1992ApJ…400L…1W",
        ["ads"],
        "1992ApJ...400L...1W",
        "http://ui.adsabs.harvard.edu/#abs/1992ApJ...400L...1W",
    ),
    (
        "0000000218250097",
        ["orcid", "isni"],
        "0000-0002-1825-0097",
        "http://orcid.org/0000-0002-1825-0097",
    ),
    (
        "http://orcid.org/0000-0002-1825-0097",
        ["orcid", "url"],
        "0000-0002-1825-0097",
        "http://orcid.org/0000-0002-1825-0097",
    ),
    (
        "https://orcid.org/0000-0002-1825-0097",
        ["orcid", "url"],
        "0000-0002-1825-0097",
        "http://orcid.org/0000-0002-1825-0097",
    ),
    (
        "0000-0002-1694-233X",
        ["orcid", "isni"],
        "0000-0002-1694-233X",
        "http://orcid.org/0000-0002-1694-233X",
    ),
    (
        "0009-0005-6000-7479",
        ["orcid", "isni"],
        "0009-0005-6000-7479",
        "http://orcid.org/0009-0005-6000-7479",
    ),
    (
        "https://orcid.org/0009-0002-4767-9017",
        ["orcid", "url"],
        "0009-0002-4767-9017",
        "http://orcid.org/0009-0002-4767-9017",
    ),
    ("1422-4586-3573-0476", ["isni"], "", ""),
    ("https://isni.org/isni/1422-4586-3573-0476", ["isni"], "", ""),
    (
        "arXiv:1310.2590",
        [
            "arxiv",
        ],
        "arXiv:1310.2590",
        "http://arxiv.org/abs/arXiv:1310.2590",
    ),
    (
        "arxiv:1310.2590",
        [
            "arxiv",
        ],
        "arXiv:1310.2590",
        "http://arxiv.org/abs/arXiv:1310.2590",
    ),
    (
        "1310.2590",
        [
            "arxiv",
        ],
        "arXiv:1310.2590",
        "http://arxiv.org/abs/arXiv:1310.2590",
    ),
    (
        "math.GT/0309136",
        [
            "arxiv",
        ],
        "arXiv:math/0309136",
        "http://arxiv.org/abs/arXiv:math/0309136",
    ),
    (
        "hep-th/9901001v27",
        [
            "arxiv",
        ],
        "arXiv:hep-th/9901001v27",
        "http://arxiv.org/abs/arXiv:hep-th/9901001v27",
    ),
    (
        "arxiv:math.GT/0309136v2",
        [
            "arxiv",
        ],
        "arXiv:math/0309136v2",
        "http://arxiv.org/abs/arXiv:math/0309136v2",
    ),
    (
        "arXiv:hep-th/9901001v27",
        [
            "arxiv",
        ],
        "arXiv:hep-th/9901001v27",
        "http://arxiv.org/abs/arXiv:hep-th/9901001v27",
    ),
    (
        "9912.12345v2",
        [
            "arxiv",
        ],
        "arXiv:9912.12345v2",
        "http://arxiv.org/abs/arXiv:9912.12345v2",
    ),
    (
        "arXiv:hep-th/1601.07616",
        [
            "arxiv",
        ],
        "arXiv:1601.07616",
        "http://arxiv.org/abs/arXiv:1601.07616",
    ),
    (
        "hep-th/1601.07616",
        [
            "arxiv",
        ],
        "arXiv:1601.07616",
        "http://arxiv.org/abs/arXiv:1601.07616",
    ),
    (
        "http://d-nb.info/gnd/1055864695",
        ["gnd", "url"],
        "gnd:1055864695",
        "http://d-nb.info/gnd/1055864695",
    ),
    (
        "1300000000",
        ["gnd", "pmid"],
        "gnd:1300000000",
        "http://d-nb.info/gnd/1300000000",
    ),
    (
        "gnd:1300000000",
        ["gnd"],
        "gnd:1300000000",
        "http://d-nb.info/gnd/1300000000",
    ),
    (
        "http://d-nb.info/gnd/1300000000",
        ["gnd", "url"],
        "gnd:1300000000",
        "http://d-nb.info/gnd/1300000000",
    ),
    (
        "140000000X",
        ["gnd"],
        "gnd:140000000X",
        "http://d-nb.info/gnd/140000000X",
    ),
    (
        "gnd:140000000X",
        ["gnd"],
        "gnd:140000000X",
        "http://d-nb.info/gnd/140000000X",
    ),
    (
        "http://d-nb.info/gnd/140000000X",
        ["gnd", "url"],
        "gnd:140000000X",
        "http://d-nb.info/gnd/140000000X",
    ),
    (
        "GND:4079154-3",
        [
            "gnd",
        ],
        "gnd:4079154-3",
        "http://d-nb.info/gnd/4079154-3",
    ),
    (
        "4079154-3",
        [
            "gnd",
        ],
        "gnd:4079154-3",
        "http://d-nb.info/gnd/4079154-3",
    ),
    (
        "SRX3529244",
        [
            "sra",
        ],
        "",
        "http://www.ebi.ac.uk/ena/data/view/SRX3529244",
    ),
    (
        "SRR6437777",
        [
            "sra",
        ],
        "",
        "http://www.ebi.ac.uk/ena/data/view/SRR6437777",
    ),
    (
        "PRJNA224116",
        [
            "bioproject",
        ],
        "",
        "http://www.ebi.ac.uk/ena/data/view/PRJNA224116",
    ),
    (
        "SAMN08289383",
        [
            "biosample",
        ],
        "",
        "http://www.ebi.ac.uk/ena/data/view/SAMN08289383",
    ),
    (
        "ENSG00000012048",
        [
            "ensembl",
        ],
        "",
        "http://www.ensembl.org/id/ENSG00000012048",
    ),
    (
        "ENSMUST00000017290",
        [
            "ensembl",
        ],
        "",
        "http://www.ensembl.org/id/ENSMUST00000017290",
    ),
    (
        "ENSG00000012048.15",
        [
            "ensembl",
        ],
        "",
        "http://www.ensembl.org/id/ENSG00000012048",
    ),
    (
        "P02833",
        [
            "uniprot",
        ],
        "",
        "http://purl.uniprot.org/uniprot/P02833",
    ),
    (
        "Q9GYV0",
        [
            "uniprot",
        ],
        "",
        "http://purl.uniprot.org/uniprot/Q9GYV0",
    ),
    (
        "NZ_JXSL01000036.1",
        [
            "refseq",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/entrez/viewer.fcgi?val=NZ_JXSL01000036.1",
    ),
    (
        "NM_206454",
        [
            "refseq",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/entrez/viewer.fcgi?val=NM_206454",
    ),
    (
        "XM_002113800.1",
        [
            "refseq",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/entrez/viewer.fcgi?val=XM_002113800.1",
    ),
    (
        "GCA_000002275.2",
        [
            "genome",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/assembly/GCA_000002275.2",
    ),
    (
        "GCF_000001405.38",
        [
            "genome",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/assembly/GCF_000001405.38",
    ),
    (
        "GPL9",
        [
            "geo",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL9",
    ),
    (
        "GSM888",
        [
            "geo",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM888",
    ),
    (
        "GSE55396",
        [
            "geo",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE55396",
    ),
    (
        "GDS1234",
        [
            "geo",
        ],
        "",
        "http://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GDS1234",
    ),
    (
        "A-MEXP-1171",
        [
            "arrayexpress_array",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/arrays/A-MEXP-1171",
    ),
    (
        "A-AFFY-17",
        [
            "arrayexpress_array",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/arrays/A-AFFY-17",
    ),
    (
        "E-MEXP-1712",
        [
            "arrayexpress_experiment",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/experiments/E-MEXP-1712",
    ),
    (
        "E-MTAB-424",
        [
            "arrayexpress_experiment",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/experiments/E-MTAB-424",
    ),
    (
        "E-MTAB-4020",
        [
            "arrayexpress_experiment",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/experiments/E-MTAB-4020",
    ),
    (
        "E-TABM-14",
        [
            "arrayexpress_experiment",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/experiments/E-TABM-14",
    ),
    (
        "E-FLYC-6",
        [
            "arrayexpress_experiment",
        ],
        "",
        "http://www.ebi.ac.uk/arrayexpress/experiments/E-FLYC-6",
    ),
    (
        "hal:inserm-13102590",
        [
            "hal",
        ],
        "inserm-13102590",
        "http://hal.archives-ouvertes.fr/inserm-13102590",
    ),
    (
        "inserm-13102590",
        [
            "hal",
        ],
        "inserm-13102590",
        "http://hal.archives-ouvertes.fr/inserm-13102590",
    ),
    (
        "mem_13102590",
        [
            "hal",
        ],
        "mem_13102590",
        "http://hal.archives-ouvertes.fr/mem_13102590",
    ),
    (
        "ascl:1908.011",
        [
            "ascl",
        ],
        "ascl:1908.011",
        "http://ascl.net/1908.011",
    ),
    (
        "swh:1:cnt:94a9ed024d3859793618152ea559a168bbcbb5e2",
        [
            "swh",
        ],
        "swh:1:cnt:94a9ed024d3859793618152ea559a168bbcbb5e2",
        (
            "http://archive.softwareheritage.org/"
            "swh:1:cnt:94a9ed024d3859793618152ea559a168bbcbb5e2"
        ),
    ),
    (
        "swh:1:dir:d198bc9d7a6bcf6db04f476d29314f157507d505",
        [
            "swh",
        ],
        "swh:1:dir:d198bc9d7a6bcf6db04f476d29314f157507d505",
        (
            "http://archive.softwareheritage.org/"
            "swh:1:dir:d198bc9d7a6bcf6db04f476d29314f157507d505"
        ),
    ),
    (
        "swh:1:rev:309cf2674ee7a0749978cf8265ab91a60aea0f7d",
        [
            "swh",
        ],
        "swh:1:rev:309cf2674ee7a0749978cf8265ab91a60aea0f7d",
        (
            "http://archive.softwareheritage.org/"
            "swh:1:rev:309cf2674ee7a0749978cf8265ab91a60aea0f7d"
        ),
    ),
    (
        "swh:1:rel:22ece559cc7cc2364edc5e5593d63ae8bd229f9f",
        [
            "swh",
        ],
        "swh:1:rel:22ece559cc7cc2364edc5e5593d63ae8bd229f9f",
        (
            "http://archive.softwareheritage.org/"
            "swh:1:rel:22ece559cc7cc2364edc5e5593d63ae8bd229f9f"
        ),
    ),
    (
        "swh:1:snp:c7c108084bc0bf3d81436bf980b46e98bd338453",
        [
            "swh",
        ],
        "swh:1:snp:c7c108084bc0bf3d81436bf980b46e98bd338453",
        (
            "http://archive.softwareheritage.org/"
            "swh:1:snp:c7c108084bc0bf3d81436bf980b46e98bd338453"
        ),
    ),
    (
        (
            "swh:1:dir:d198bc9d7a6bcf6db04f476d29314f157507d505"
            ";origin=https://github.com/user/repo"
        ),
        [
            "swh",
        ],
        (
            "swh:1:dir:d198bc9d7a6bcf6db04f476d29314f157507d505"
            ";origin=https://github.com/user/repo"
        ),
        (
            "http://archive.softwareheritage.org/"
            "swh:1:dir:d198bc9d7a6bcf6db04f476d29314f157507d505"
            ";origin=https://github.com/user/repo"
        ),
    ),
    ("03yrm5c26", ["ror"], "03yrm5c26", "http://ror.org/03yrm5c26"),
    (
        "http://ror.org/03yrm5c26",
        ["ror", "url"],
        "03yrm5c26",
        "http://ror.org/03yrm5c26",
    ),
    (
        "https://viaf.org/viaf/75121530",
        ["viaf"],
        "viaf:75121530",
        "https://viaf.org/viaf/75121530",
    ),
    (
        (
            "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
            ";origin=https://github.com/python/cpython"
            ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
            ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
            ";path=/Programs/python.c;lines=12-16"
        ),
        [
            "swh",
        ],
        (
            "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
            ";origin=https://github.com/python/cpython"
            ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
            ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
            ";path=/Programs/python.c;lines=12-16"
        ),
        (
            "http://archive.softwareheritage.org/"
            "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
            ";origin=https://github.com/python/cpython"
            ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
            ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
            ";path=/Programs/python.c;lines=12-16"
        ),
    ),
    (
        (
            "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
            ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
            ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
            ";path=/Programs/python.c;lines=12-16"
            ";origin=https://github.com/python/cpython"
        ),
        [
            "swh",
        ],
        (
            "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
            ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
            ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
            ";path=/Programs/python.c;lines=12-16"
            ";origin=https://github.com/python/cpython"
        ),
        (
            "http://archive.softwareheritage.org/"
            "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
            ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
            ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
            ";path=/Programs/python.c;lines=12-16"
            ";origin=https://github.com/python/cpython"
        ),
    ),
    (
        "wikidata:Q303",
        ["wikidata"],
        "Q303",
        "https://www.wikidata.org/entity/Q303",
    ),
    (
        "custom_scheme_valid",
        ["custom_scheme"],
        "custom_scheme_valid",
        "http://custom/scheme/custom_scheme_valid",
    ),
    (
        "user1@example.com",
        ["email"],
        "user1@example.com",
        "",
    ),
    (
        "5b5056cbf89049064b44d5101764aaae42eb1447",
        ["sha1"],
        "5b5056cbf89049064b44d5101764aaae42eb1447",
        "",
    ),
    ("W2741809807", ["openalex"], "W2741809807", "https://openalex.org/W2741809807"),
    ("A5010416163", ["openalex"], "A5010416163", "https://openalex.org/A5010416163"),
    (
        "31253.11.sciencedb.13238",
        ["cstr"],
        "31253.11.sciencedb.13238",
        "",
    ),
    (
        "RRID:SCR_014641",
        ["rrid"],
        "RRID:SCR_014641",
        "http://scicrunch.org/resolver/RRID:SCR_014641",
    ),
    (
        "https://raid.org/10.83962/fb5be317",
        ["url", "raid"],
        "https://raid.org/10.83962/fb5be317",
        "https://raid.org/10.83962/fb5be317",
    ),
    (
        "https://raid.org/10.83962/f2a7645d",
        ["url", "raid"],
        "https://raid.org/10.83962/f2a7645d",
        "https://raid.org/10.83962/f2a7645d",
    ),
]


def test_detect_schemes(entry_points):
    """Test scheme detection."""

    for i, expected_schemes, normalized_value, url_value in identifiers:
        schemes = idutils.detect_identifier_schemes(i)
        assert schemes == expected_schemes, i


def test_is_type():
    """Test type detection."""
    for i, schemes, normalized_value, url_value in identifiers:
        for s in schemes:
            if not s.startswith("custom"):
                assert getattr(idutils, "is_%s" % s)(i)


def test_normalize_pid():
    """Test persistent id normalization."""
    for i, expected_schemes, normalized_value, url_value in identifiers:
        assert idutils.normalize_pid(i, expected_schemes[0]) == (normalized_value or i)

    assert idutils.normalize_pid(None, "handle") is None


def test_idempotence(entry_points):
    """Test persistent id normalization."""
    for i, expected_schemes, normalized_value, url_value in identifiers:
        val_norm = idutils.normalize_pid(i, expected_schemes[0])
        assert expected_schemes[0] in idutils.detect_identifier_schemes(val_norm)


def test_to_url(entry_points):
    """Test URL generation."""
    for i, expected_schemes, normalized_value, url_value in identifiers:
        assert idutils.to_url(i, expected_schemes[0]) == url_value
        assert idutils.to_url(
            i,
            expected_schemes[0],
            url_scheme="https",
        ) == (
            url_value.replace("http://", "https://")
            # If the value is already a URL its scheme is preserved
            if expected_schemes[0] not in ["purl", "url"]
            else url_value
        )


def test_valueerror(entry_points):
    """Test for bad validators."""
    # Many validators rely on a special length of the identifier before
    # testing further. This test, checks that the validators are still
    # well-behaved when the length matches, but the persistent identifier
    # is invalid.
    for i in range(20):
        nonsense_pid = "a" * i
        assert idutils.detect_identifier_schemes(nonsense_pid) == []


def test_compund_ean():
    """Test EAN validation."""
    assert idutils.is_ean("4006381333931")
    assert idutils.is_ean("73513537")


def test_compund_isbn():
    """Test ISBN validation."""
    assert idutils.is_isbn("978-3-905673-82-1")
    assert idutils.is_isbn13("978-3-905673-82-1")
    assert not idutils.is_isbn10("978-3-905673-82-1")
    assert idutils.is_isbn("0-9752298-0-X")
    assert not idutils.is_isbn13("0-9752298-0-X")
    assert idutils.is_isbn10("0-9752298-0-X")


def test_doi():
    """Test DOI validation."""
    assert idutils.is_doi("10.1000/123456")
    assert idutils.is_doi("10.1038/issn.1476-4687")
    assert idutils.is_doi("10.1000.10/123456")
    assert not idutils.is_doi("10.1000/")
    assert not idutils.is_doi("10.10O0/123456")
    assert not idutils.is_doi("10.1.NOTGOOD.0/123456")


def test_url():
    """Test URL validation."""
    for i, expected_schemes, normalized_value, url_value in identifiers:
        if url_value:
            assert idutils.is_url(url_value)


def test_ascl():
    """Test ASCL validation."""
    assert idutils.is_ascl("ascl:1908.011")
    assert idutils.is_ascl("ascl:1908.0113")
    assert not idutils.is_ascl("1990.0803")


def test_swh():
    """Test SWHID validation"""

    swh_with_bad_path_qualifier_value = (
        "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/python/cpython"
        ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
        ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
        ";path=Programs/python.c;lines=12-16"
    )
    assert not idutils.is_swh(swh_with_bad_path_qualifier_value)

    swh_with_bad_origin_qualifier_value = (
        "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/py%thon/cpython"
        ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
        ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
        ";path=/Programs/python.c;lines=12-16"
    )
    assert not idutils.is_swh(swh_with_bad_origin_qualifier_value)

    swh_with_bad_visit_qualifier_value = (
        "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/python/cpython"
        ";visit=https://github.com/python/cpython"
        ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
        ";path=/Programs/python.c;lines=1-2"
    )
    assert not idutils.is_swh(swh_with_bad_visit_qualifier_value)

    swh_with_bad_anchor_qualifier_value = (
        "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/python/cpython"
        ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
        ";anchor=https://github.com/python/cpython"
        ";path=/Programs/python.c;lines=1-2"
    )
    assert not idutils.is_swh(swh_with_bad_anchor_qualifier_value)

    swh_with_bad_lines_qualifier_value = (
        "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/python/cpython"
        ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
        ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
        ";path=/Programs/python.c;lines=12--16"
    )
    assert not idutils.is_swh(swh_with_bad_lines_qualifier_value)

    swh_with_bad_lines_qualifier_value = (
        "swh:1:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/python/cpython"
        ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
        ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
        ";path=/Programs/python.c;lines="
    )
    assert not idutils.is_swh(swh_with_bad_lines_qualifier_value)

    swh_with_bad_scheme_version_value = (
        "swh:2:cnt:78e48f800c950530e36d3712d9e2e89673f23562"
        ";origin=https://github.com/python/cpython"
        ";visit=swh:1:snp:cd510e99a42139ed36f15a5774301c113c3e494b"
        ";anchor=swh:1:rel:ae1f6af15f3e4110616801e235873e47fd7d1977"
        ";path=/Programs/python.c;lines=1-2"
    )
    assert not idutils.is_swh(swh_with_bad_scheme_version_value)


def test_wikidata():
    """Test wikidata validation."""
    assert idutils.is_wikidata("wikidata:Q303")
    assert idutils.is_wikidata("Q303")
    assert idutils.is_wikidata("https://www.wikidata.org/entity/Q303")
    assert not idutils.is_wikidata("wikidata:Q30a")
    assert not idutils.is_wikidata("Q30a")
    assert not idutils.is_wikidata("http://www.wikidata.org/entity/Q30a")


def test_openalex():
    """Test OpenAlex validation."""
    assert idutils.is_openalex("W2741809807")
    assert idutils.is_openalex("openalex:A5023888391")
    assert idutils.is_openalex("https://openalex.org/S2739401519")
    assert idutils.is_openalex("C1234567")
    assert idutils.is_openalex("P1234567")
    assert idutils.is_openalex("F1234567")
    assert idutils.is_openalex("I1234567")
    assert not idutils.is_openalex("Q303")
    assert not idutils.is_openalex("openalex:Q1234567")
    assert not idutils.is_openalex("https://openalex.org/Q1234567")


def test_raid():
    """Test RAiD validation and normalization."""
    # Bare short forms.
    assert idutils.is_raid("10.26259/0e59e9a5")
    assert idutils.is_raid("10.83962/fb5be317")

    # Full URL forms, including a mixed-case scheme/host.
    assert idutils.is_raid("https://raid.org/10.26259/0e59e9a5")
    assert idutils.is_raid("https://raid.org/10.83962/f2a7645d")
    assert idutils.is_raid("HTTPS://RAID.ORG/10.26259/0E59E9A5")

    assert not idutils.is_raid("")
    assert not idutils.is_raid("not-a-raid")
    assert not idutils.is_raid("11.26259/0e59e9a5")  # does not start with 10
    assert not idutils.is_raid("102.26259/0e59e9a5")  # "102." is not a real RAiD prefix

    # Normalization strips the resolver prefix, leaving the bare form.
    assert idutils.normalize_raid("10.26259/0e59e9a5") == "10.26259/0e59e9a5"
    assert (
        idutils.normalize_raid("https://raid.org/10.26259/0e59e9a5")
        == "10.26259/0e59e9a5"
    )
    assert (
        idutils.normalize_raid("HTTPS://RAID.ORG/10.26259/0E59E9A5")
        == "10.26259/0E59E9A5"
    )

    # Resolver URL generation.
    assert (
        idutils.to_url("10.26259/0e59e9a5", "raid")
        == "http://raid.org/10.26259/0e59e9a5"
    )
    assert (
        idutils.to_url("10.26259/0e59e9a5", "raid", "https")
        == "https://raid.org/10.26259/0e59e9a5"
    )

    # RAiDs are issued as DOIs via DataCite and reuse the DOI "10.xxxx/yyyy"
    # namespace, so RAiD and DOI are format-identical; there is no
    # format-level disambiguator. Any "10.xxxx/yyyy" identifier validates as
    # both DOI and RAiD.
    for shared in ("10.26259/0e59e9a5", "10.83962/fb5be317"):
        assert idutils.is_doi(shared)
        assert idutils.is_raid(shared)

    # detect_identifier_schemes() prefers "doi" for the shared namespace, so
    # detection of existing DOIs is unaffected by RAiD support. A raid.org
    # URL is the only form reported as "raid".
    assert idutils.detect_identifier_schemes("10.26259/0e59e9a5") == ["doi", "handle"]
    assert "raid" in idutils.detect_identifier_schemes(
        "https://raid.org/10.83962/fb5be317"
    )


def test_isni():
    """Test ISNI validation."""
    assert idutils.is_isni("1422-4586-3573-0476")
    assert idutils.is_isni("http://isni.org/isni/1422-4586-3573-0476")
    assert idutils.is_isni("https://isni.org/isni/1422-4586-3573-0476")
    assert idutils.is_isni("0009-0005-6000-7479")
    assert not idutils.is_isni("http://orcid.org/0009-0005-6000-7479")
    assert not idutils.is_isni("https://orcid.org/0009-0005-6000-7479")


def test_gnd():
    """Test that a GND identifier is matched as a whole."""
    for val in (
        "118604740",
        "gnd:118604740",
        "https://d-nb.info/gnd/118604740",
        "https://d-nb.info/gnd/118604740/",
        "https://d-nb.info/gnd/118604740/about/lds",
        "https://d-nb.info/gnd/118604740#data",
    ):
        assert idutils.is_gnd(val)
        assert idutils.normalize_gnd(val) == "gnd:118604740"

    # Too long, must not be cut down to the identifier of another record.
    assert not idutils.is_gnd("10123456789")
    assert not idutils.is_gnd("gnd:10123456789")
    assert not idutils.is_gnd("https://d-nb.info/gnd/10123456789")
    assert not idutils.is_gnd("4079154-35")

    # An ISSN with a wrong check digit, a date and a handle.
    assert idutils.detect_identifier_schemes("1050-1241") == []
    assert idutils.detect_identifier_schemes("2020-12-31") == []
    assert idutils.detect_identifier_schemes("12345-6/abc") == ["handle"]


def test_uniprot():
    """Test that a UniProt accession is matched as a whole."""
    for val in ("P12345", "P12345.2", "A2BC19", "A2BC19.2", "A0A022YWF9"):
        assert idutils.is_uniprot(val)
    for val in ("P123456", "A2BC199", "A2BC19-foo", "A0A022YWF9X"):
        assert not idutils.is_uniprot(val)
