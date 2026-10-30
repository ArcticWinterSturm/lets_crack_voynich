import os

from box import memory

PROGRAMS = ("geo_readback", "geo_readback2", "geo_readback3", "label_readback", "wheel_vm_power")


def test_family_stars_the_shard_and_the_piece():
    assert memory.family("sito_12of600_ofr_c23-12_m3") == "sito_Nof600_ofr_c23-12_m3"
    assert memory.family("teorie_o2_v13_page_s6_ofr_rukopis-null1_s2") == "teorie_o2_v13_page_s6_ofr_N"
    assert memory.family("jadro_letter_ofr_kontrola-states") == "jadro_letter_ofr_N"
    assert memory.family("jadro_letter_ofr") == "jadro_letter_ofr"
    assert memory.family("geo_readback3d_3aq_power_qq_05") == "geo_readback3d_3aq_power_qq_N"
    assert memory.family("geo_readback_f66r_plant_00") == "geo_readback_f66r_plant_N"
    assert memory.family("wheel_vm_power_A_01_0of4") == "wheel_vm_power_A_01_Nof4"
    assert memory.family("hruba_3of20_latin_shbench_open_s2_cap1_prevword_k0") == "hruba_Nof20_latin_shbench_open_s2_cap1_prevword_k0"


def test_sieve_and_skeleton_families_keep_their_rules():
    assert memory.family("sieve_pool_l2xd_cut_c104_105_0") == "sieve_pool_l2xd_cut"
    assert memory.family("sieve_pool_l2x_cut_244of36040") == "sieve_pool_l2x_cut_Nof36040"
    assert memory.family("kostra_p2v2_k2c23copy3first1rnearest_g2-4_A") == "kostra_p2v2"


def test_relatives_are_the_same_role_of_the_same_program_in_any_wave():
    assert memory.program_of("geo_readback3d_3aq_power_qq_N", PROGRAMS) == ("geo_readback3", "d", "3aq_power_qq_N")
    assert memory.program_of("geo_readback2b2_2aq_timm2_wheel1_N", PROGRAMS) == ("geo_readback2", "b2", "2aq_timm2_wheel1_N")
    assert memory.program_of("geo_readback_f66r_plant_N", PROGRAMS) == ("geo_readback", "", "f66r_plant_N")
    assert memory.program_of("sito_Nof15_latin_c23_m3", PROGRAMS) is None
    assert memory.relative_key("geo_readback3d_3aq_power_qq_N", PROGRAMS) == memory.relative_key("geo_readback3c_3aq_power_qq_N", PROGRAMS)
    assert memory.relative_key("geo_readback3d_3aq_power_qq_N", PROGRAMS) != memory.relative_key("geo_readback2d_2aq_power_qq_N", PROGRAMS)


def test_inherited_takes_the_largest_relative_and_the_old_shard_keys():
    stored = {
        "geo_readback3c_3aq_power_qq_05": {"peak_mb": 1909},
        "geo_readback3c_3aq_power_qq_06": {"peak_mb": 1937},
        "geo_readback3b_3aq_power_qp_N": {"peak_mb": 4000},
        "geo_readback3d_3aq_power_qq_N": {"peak_mb": 9999},
        "geo_readback3d_3aq_power_qq_01": {"peak_mb": 2000},
    }
    assert memory.inherited_mb("geo_readback3d_3aq_power_qq_N", stored, PROGRAMS) == 2000
    assert memory.inherited_mb("geo_readback3e_3aq_timm_real_N", stored, PROGRAMS) == 0
    assert memory.inherited_mb("sito_Nof15_latin_c23_m3", stored, PROGRAMS) == 0


def test_estimate_trusts_the_family_then_its_relatives_then_the_default():
    assert memory.estimate("geo_readback3d_x", 700, True, inherited=2000) == 700
    assert memory.estimate("geo_readback3d_x", 100, False, inherited=2000) == round(2000 * memory.RELATIVE_MARGIN)
    assert memory.estimate("geo_readback3d_x", 3000, False, inherited=2000) == 3000
    assert memory.estimate("geo_readback3d_x", 0, False) == memory.MEM_DEFAULT_MB
    assert memory.estimate("sito_1of15_latin", 0, False) == memory.MEM_UNTRUSTED_FAMILY_MB["sito_"]
    assert memory.estimate("geo_readback3d_x", 700, True, flagged_mb=1000) == round(1000 * memory.MEMNEED_GROWTH)
    assert memory.trusted(memory.MEM_MIN_SAMPLES, 0) and memory.trusted(0, memory.MEM_MIN_JOBS) and not memory.trusted(1, 1)


def test_tree_memory_reads_rss_and_high_water_mark_from_proc():
    rss, hwm = memory.tree_memory_mb(os.getpid())
    assert 0 < rss <= hwm
    assert memory.tree_memory_mb(2**22 + 1) is None
    assert memory.available_mb() > 0
