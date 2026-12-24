makeLesson("S380", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Hái"
      ],
      [
        "set",
        "i",
        0
      ],
      [
        "set",
        "Mật",
        0
      ],
      [
        "set",
        "Đôi",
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
            "add",
            "i",
            1
          ],
          [
            "set",
            "Giọt",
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
            "either",
            [
              "=",
              [
                "var",
                "i"
              ],
              [
                "var",
                "Thưởng"
              ]
            ],
            [
              [
                "add",
                "Mật",
                [
                  "var",
                  "Giọt"
                ]
              ],
              [
                "add",
                "Mật",
                [
                  "var",
                  "Giọt"
                ]
              ],
              [
                "set",
                "Đôi",
                1
              ]
            ],
            [
              [
                "add",
                "Mật",
                [
                  "var",
                  "Giọt"
                ]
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
            "Đôi"
          ],
          1
        ],
        [
          [
            "send",
            "Báo"
          ],
          [
            "say",
            [
              "join",
              "Mật ",
              [
                "var",
                "Mật"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Chưa thưởng"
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
        "Thưởng",
        2
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "push",
        3,
        "Dãy"
      ],
      [
        "push",
        4,
        "Dãy"
      ],
      [
        "go",
        -36,
        8
      ],
      [
        "say",
        "Chọn bông"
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
            "Hái"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Báo"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Đôi"
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Báo"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "i",
    "Giọt",
    "Thưởng",
    "Mật",
    "Đôi",
    "Biển"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Giọt"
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
        "Thưởng",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Thưởng": 2,
    "Mật": 12,
    "Đôi": 1,
    "Biển": 1,
    "list": "2,3,4",
    "say": "Mật 12",
    "x": -36,
    "startX": -36
  },
  "hint": "Dời lượt thưởng:Đổi lượt thưởng từ 2 thành 1.",
  "positions": [
    [
      -36,
      8
    ],
    [
      88,
      26
    ],
    [
      6,
      -28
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
    "guide": "Bấm Ong. Lượt được thưởng nhân đôi mật, lượt sau thưởng hết hiệu lực.",
    "call": "Báo phần mật được thưởng riêng",
    "alt": 4
  }
});
