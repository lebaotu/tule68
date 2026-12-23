makeLesson("S133", {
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
        "Đảo",
        0
      ],
      [
        "set",
        "Đầu",
        0
      ],
      [
        "set",
        "Đuôi",
        0
      ],
      [
        "say",
        "Sách đang mở"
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
            "set",
            "Chỗ",
            4
          ],
          [
            "tempo",
            108
          ],
          [
            "send",
            "Lùi"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Lùi"
      ],
      [
        "repeat",
        4,
        [
          [
            "set",
            "Nốt",
            [
              "item",
              [
                "var",
                "Chỗ"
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
            "if",
            [
              "=",
              [
                "var",
                "Đảo"
              ],
              0
            ],
            [
              [
                "set",
                "Đầu",
                [
                  "var",
                  "Nốt"
                ]
              ]
            ]
          ],
          [
            "set",
            "Đuôi",
            [
              "var",
              "Nốt"
            ]
          ],
          [
            "add",
            "Đảo",
            1
          ],
          [
            "add",
            "Chỗ",
            -1
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Đầu"
          ],
          72
        ],
        [
          [
            "either",
            [
              "=",
              [
                "var",
                "Đuôi"
              ],
              60
            ],
            [
              [
                "say",
                "Câu đảo"
              ],
              [
                "send",
                "Hót"
              ]
            ],
            [
              [
                "say",
                "Sai đuôi"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Sai đầu"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        80,
        40
      ]
    ],
    [
      1,
      [
        "receive",
        "Hót"
      ],
      [
        "say",
        "Hót ngược"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        -150,
        80
      ]
    ],
    [
      2,
      [
        "receive",
        "Hót"
      ],
      [
        "set",
        "Số",
        [
          "var",
          "Đảo"
        ]
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "wear",
        "Một"
      ]
    ],
    [
      3,
      [
        "receive",
        "Hót"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Chỗ",
    "Đảo",
    "Nốt",
    "Đầu",
    "Đuôi",
    "Số"
  ],
  "lists": {
    "Dãy": [
      60,
      64,
      67,
      72
    ]
  },
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        2,
        2,
        5
      ],
      "kind": "variable",
      "wrong": [
        "add",
        "Chỗ",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Đầu": 72,
    "Đuôi": 60,
    "Đảo": 4,
    "Số": 4,
    "notes": 4,
    "say": "Hót ngược",
    "tempo": 108,
    "list": "60,64,67,72",
    "Khóa": 1
  },
  "hint": "Đứng yên chỗ đọc:Đổi bước lùi từ trừ 1 thành cộng 0.",
  "positions": [
    [
      -50,
      10
    ],
    [
      80,
      40
    ],
    [
      -150,
      80
    ],
    [
      20,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    70
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Nốt nhạc để kéo lùi. Đọc bốn nốt trong sách từ cuối về đầu. Chim hót khi nốt mở đầu của câu đảo là 72 và nốt kết là 60.",
    "call": "Chim hót câu đảo ngược",
    "alt": 4
  },
  "music": true
});
