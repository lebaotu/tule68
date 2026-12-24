makeLesson("S125", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Nối"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        3,
        [
          [
            "set",
            "Thử",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Cuối"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "if",
            [
              "=",
              [
                "var",
                "Thử"
              ],
              [
                "var",
                "Đầu"
              ]
            ],
            [
              [
                "set",
                "Chọn",
                [
                  "var",
                  "Thử"
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        [
          "length",
          "Dãy"
        ],
        [
          [
            "set",
            "Nốt",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
            ]
          ],
          [
            "note",
            [
              "var",
              "Nốt"
            ],
            0.25
          ],
          [
            "add",
            "i",
            1
          ]
        ]
      ],
      [
        "note",
        [
          "var",
          "Chọn"
        ],
        0.5
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Chọn"
          ],
          [
            "var",
            "Đầu"
          ]
        ],
        [
          [
            "send",
            "Liền"
          ],
          [
            "say",
            "Nối được"
          ]
        ],
        [
          [
            "say",
            "Đứt câu"
          ]
        ]
      ]
    ],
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
        "Đầu",
        60
      ],
      [
        "set",
        "Chọn",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "wipe",
        "Cuối"
      ],
      [
        "push",
        60,
        "Dãy"
      ],
      [
        "push",
        64,
        "Dãy"
      ],
      [
        "push",
        67,
        "Dãy"
      ],
      [
        "push",
        67,
        "Cuối"
      ],
      [
        "push",
        64,
        "Cuối"
      ],
      [
        "push",
        60,
        "Cuối"
      ],
      [
        "go",
        -40,
        20
      ],
      [
        "say",
        "Hát thử"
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
            "send",
            "Nối"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Liền"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "receive",
        "Liền"
      ],
      [
        "set",
        "Giờ",
        [
          "var",
          "Chọn"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Đầu",
    "Thử",
    "Chọn",
    "Nốt",
    "i",
    "Giờ"
  ],
  "lists": {
    "Dãy": [],
    "Cuối": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Nốt",
    "Thử"
  ],
  "bugs": [
    {
      "path": [
        1,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Đầu",
        61
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Đầu": 60,
    "Chọn": 60,
    "Giờ": 60,
    "notes": 4,
    "say": "Nối được",
    "list": "60,64,67",
    "x": -40,
    "startX": -40
  },
  "hint": "Lệch nốt mở đầu:Đổi nốt mở đầu từ 60 thành 61.",
  "positions": [
    [
      -40,
      20
    ],
    [
      90,
      30
    ],
    [
      -140,
      70
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36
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
    "guide": "Bấm Nốt nhạc. Hát câu 60, 64, 67 rồi thử các nốt kết. Giữ nốt kết trùng nốt mở đầu để Chim sẻ nối hai câu.",
    "call": "Chim sẻ nối được hai câu liền",
    "alt": 4
  },
  "music": true
});
