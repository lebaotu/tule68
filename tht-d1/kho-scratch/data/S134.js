makeLesson("S134", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Lái"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Phải",
        0
      ],
      [
        "set",
        "Trái",
        0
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
          ],
          [
            "either",
            [
              ">",
              [
                "var",
                "Nốt"
              ],
              70
            ],
            [
              [
                "dir",
                90
              ],
              [
                "move",
                40
              ],
              [
                "add",
                "Phải",
                1
              ]
            ],
            [
              [
                "dir",
                -90
              ],
              [
                "move",
                20
              ],
              [
                "add",
                "Trái",
                1
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Phải"
          ],
          2
        ],
        [
          [
            "send",
            "Ghé"
          ],
          [
            "say",
            "Ghé trạm"
          ]
        ],
        [
          [
            "say",
            "Lạc hướng"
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
        "Phải",
        0
      ],
      [
        "set",
        "Trái",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        74,
        "Dãy"
      ],
      [
        "push",
        55,
        "Dãy"
      ],
      [
        "push",
        74,
        "Dãy"
      ],
      [
        "dir",
        90
      ],
      [
        "go",
        -40,
        20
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
            100
          ],
          [
            "send",
            "Lái"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Ghé"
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
        "Ghé"
      ],
      [
        "set",
        "Giờ",
        [
          "var",
          "Phải"
        ]
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "go",
        160,
        -80
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "i",
    "Nốt",
    "Phải",
    "Trái",
    "Giờ"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Nốt"
  ],
  "bugs": [
    {
      "path": [
        0,
        5,
        2,
        3,
        1
      ],
      "kind": "variable",
      "wrong": [
        ">",
        [
          "var",
          "Nốt"
        ],
        80
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Phải": 2,
    "Trái": 1,
    "Giờ": 2,
    "notes": 3,
    "tempo": 100,
    "list": "74,55,74",
    "say": "Ghé trạm",
    "x": 20,
    "y": 20,
    "startX": -40,
    "dir": 90
  },
  "hint": "Nâng ngưỡng cao:Đổi ngưỡng nốt cao từ 70 thành 80.",
  "positions": [
    [
      -40,
      20
    ],
    [
      130,
      60
    ],
    [
      -150,
      80
    ],
    [
      160,
      -80
    ]
  ],
  "upright": true,
  "sizes": [
    32,
    36,
    36,
    36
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
    "guide": "Bấm Xe nhỏ. Nốt trên 70 rẽ phải 40 bước. Nốt từ 70 trở xuống rẽ trái 20 bước. Đủ hai lần rẽ phải thì xe ghé trạm.",
    "call": "Xe ghé trạm theo bản nhạc",
    "alt": 4
  },
  "dense": true,
  "music": true
});
