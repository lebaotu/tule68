makeLesson("S118", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Mã",
        2
      ],
      [
        "set",
        "Tiếng",
        0
      ],
      [
        "go",
        -90,
        10
      ],
      [
        "say",
        "Chọn còi"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "tempo",
            96
          ],
          [
            "send",
            "Còi"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Còi"
      ],
      [
        "note",
        70,
        0.25
      ],
      [
        "add",
        "Tiếng",
        1
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Mã"
          ],
          2
        ],
        [
          [
            "note",
            67,
            0.25
          ],
          [
            "add",
            "Tiếng",
            1
          ],
          [
            "go",
            -90,
            10
          ],
          [
            "say",
            "Quay lại"
          ]
        ],
        [
          [
            "dx",
            140
          ],
          [
            "say",
            "Rời bến"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Còi"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        120,
        -24
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Mã",
    "Tiếng"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Mã",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Mã": 2,
    "Tiếng": 2,
    "notes": 2,
    "tempo": 96,
    "say": "Quay lại",
    "x": -90,
    "y": 10,
    "startX": -90
  },
  "hint": "Chọn một tiếng:Đổi mã còi từ 2 thành 1.",
  "positions": [
    [
      -90,
      10
    ],
    [
      50,
      60
    ],
    [
      120,
      -24
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    48
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Thuyền buồm. Mã 1 là một tiếng để rời bến. Mã 2 là hai tiếng để quay lại chỗ phao.",
    "call": "Thuyền đáp đúng hiệu lệnh",
    "alt": 4
  },
  "music": true
});
