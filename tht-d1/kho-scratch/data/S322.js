makeLesson("S322", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "A1",
        1
      ],
      [
        "set",
        "A2",
        0
      ],
      [
        "set",
        "B1",
        1
      ],
      [
        "set",
        "B2",
        1
      ],
      [
        "set",
        "Số",
        0
      ],
      [
        "go",
        -40,
        10
      ],
      [
        "say",
        "Nhìn vườn"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "send",
        "Xem"
      ]
    ],
    [
      0,
      [
        "receive",
        "Xem"
      ],
      [
        "set",
        "Số",
        0
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "A1"
          ],
          0
        ],
        [
          [
            "if",
            [
              "=",
              [
                "var",
                "B1"
              ],
              1
            ],
            [
              [
                "set",
                "Số",
                1
              ]
            ]
          ]
        ]
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "A2"
          ],
          0
        ],
        [
          [
            "if",
            [
              "=",
              [
                "var",
                "B2"
              ],
              1
            ],
            [
              [
                "set",
                "Số",
                2
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Số"
          ],
          0
        ],
        [
          [
            "say",
            [
              "join",
              "Nở ",
              [
                "var",
                "Số"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Chưa thấy"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "A1",
    "A2",
    "B1",
    "B2",
    "Số"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        5
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "B2",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "A1": 1,
    "A2": 0,
    "B1": 1,
    "B2": 1,
    "Số": 2,
    "say": "Nở 2",
    "x": -40,
    "startX": -40
  },
  "hint": "Bông chưa nở:Đổi bông sau từ 1 thành 0.",
  "positions": [
    [
      -40,
      10
    ],
    [
      90,
      24
    ],
    [
      10,
      -30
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
    "guide": "Bấm Ong. Bông đổi từ đóng sang nở giữa hai lần nhìn là bông mới.",
    "call": "Hoa cũ mờ đi để lộ đáp án",
    "alt": 4
  }
});
