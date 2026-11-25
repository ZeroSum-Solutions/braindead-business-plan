"""Pinned P11R legacy dispositions, paired to reviewer-derived finding fingerprints.

Source: P11 rerun final answer and P11R-fixes.md, verified by id and cause.
Both hashes must match; changes require an explicit new fingerprint disposition.
Kept in Python so CODE core_sha covers this migration alongside the compiler.
"""

MIGRATED_DISPOSITIONS = {
    'P11R-B1': ('9f410a6e4d8a9bedf431aafc62ffea7ea9e4c80fbcc2fe338a60c56eae10d28a',
                 '4775b98ead5e403f62d1430ea1b7d25eba60923dd8d5a4b4d6fe189b076330dc'),
    'P11R-B2': ('7eeb77d6ad6ecad0c69180f2ef5d03eaacc9c3db2ecb2cde809001011c135157',
                 '2499374552171c652131504ef65dde5ba75a289c20bee431564dfcac94a64a98'),
    'P11R-B3': ('efd6d1a16c57828bf08075cb0bb11d05af77d3fd7b3eb56aeeae018f63711e1d',
                 '3307e67f5918d2c45a050e08f48c31194391933713b6df5534a8bdab59d81e06'),
    'P11R-W1': ('e898e45cdbf823276ec9afbcc02e42670db8e7b955680e25fb3e061cc6442c88',
                 '9b95dcab528199471d35bbcfd3157d2ab5ec5778ea929b769d064160cc00703c'),
    'P11R-W2': ('422047afc8386da28e00a1252c02acc86e48154e774c7b285d55b4fcc7147f5e',
                 '8678ce9ef04bbb567cd10fd3931dc4d3f21dba36b6698089288f93c2d91c176e'),
    'P11R-W3': ('82045e9dce343f33c548d10ec17cef1aa2daec4ff8ed2da67be683d18cff432e',
                 'd51cf5f067405481c477650a8d11b0e57e6cda837a3b5533a89fa18c50cd3652'),
    'P11R-W4': ('8345c9c0c2a24bd302fa0bcaab5955703f754f9017ddc14a5f81261e33263f2e',
                 '45b3e3dd478d2bf04c59fe343b96e9a343132c12497e897e1b9425d12b8b917d'),
    'P11R-W5': ('94529fde5f610ce93352c0c8759ba6ba46cf8c8d28155913c761a9e43e929da1',
                 '7a40b2588c6a379494f16502870557885f973e2048765c2cfe6e20b3a680a4a0'),
    'P11R-W6': ('10b168bc760baef7b9d2baaa3ac75f7ec73a28b66c28cd49afa4cc19f7607ed0',
                 '1dcf500f64a766e6dd475aca9d2f010655052f5f9bdd87b03c5ce9bb5c23d199'),
    'P11R-W7': ('f8a30fb9de3c56546a7811ce65d7b0e263f283e283711861479c06ed2f138907',
                 'd4a7ed1393711fb1fe80e7b06ac00663cb7bb54152c0c93f555c6df78e558152'),
    'P11R-W8': ('22b8a882b83af8e78a3af66764cf463ea1fe510daf1979a2821b1fc893d987c5',
                 '3647499c4549e0941939cd0cc37a873afbc5ed371ccf79c5b5c8d3c366e364d0'),
    'P11R-W9': ('da14dd75a030f5c79ca25b8cd3d0b91ad4991c5c5f313d34fea09e4652522de9',
                 'd77c9a967ca74e8335e7430a4d613dc6361a4384b64aed6b5e2c8cb77f19258c'),
    'P11R-W10': ('7f86c94033b89b540c86e474dd00c306f1537cc324aaeb8289caeded8637a892',
                 '0f6839f7ab2aa48e98f294969c9fbd369bc7fee0a4b487dd9f6b4f5fe2d2f865'),
    'P11R-W11': ('ff07e931ff77d01063165caea8b56c1992f43a3ba5a8cc0343dbc06fb5895d74',
                 '9515cbd2d62c8b63d728a049b0ab38e304805ce8dedccaff5d98c79e706277b5'),
    'P11R-W12': ('e886cf6ecba61ae5088afe24f1349c67306e653ccc3843a219476e9b6b79dbd6',
                 '8ce91b7e48a018d281f70ac917ad78b09cedd669cab1e2aebfa5d340bff2a145'),
    'P11R-W13': ('433d6f4befd2a781823334e155e20a58a297be9498543a22af0492ab2b44cf90',
                 '37a0972f2704bd782312edde7971d279f98103799fa2c2130509b5213481c37c'),
    'P11R-W14': ('9ee2187d3df1a46a1b320e77321b9a065255d27ec0aff270366f680e2575470b',
                 '83f82c2b9bb6581f721f86d7fc8c213f3ce9a42a4ae7214042d4b4e36d1f6a94'),
    'P11R-W15': ('2d75cf25f0d6f14be4a7b8e3f92533e30222cce827b04e314ad20dd50ff50d90',
                 '43eb5c058e1a89832eba6f8d9e43a8ca3c636c668e5a127e7e5f6b01281ea1ce'),
    'P11R-W16': ('040f67dc990a0d51e5b1d69aa88158fe782237035403676d3d92e569c2f08287',
                 '3ac3dbfb38c348acf05c1a092aed48c769aa079809e75056e1fbbd5b38b5bc85'),
}
